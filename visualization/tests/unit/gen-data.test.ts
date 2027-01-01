import { mkdtemp, readFile, rm, writeFile, mkdir } from 'node:fs/promises';
import { join } from 'node:path';
import { tmpdir } from 'node:os';

import { afterEach, describe, expect, it } from 'vitest';

import { extractAliases, generateData, parseQuestion } from '../../scripts/gen-data.mjs';
import type { DefGraph } from '../../src/types';

const tempDirs: string[] = [];

const defaultQuestion = [
  ':::question',
  'What is shown in this example?',
  '- A) One',
  '- B) Two',
  '- C) Three',
  '- D) Four',
  'Correct: A',
  ':::',
].join('\n');

const validContent = [
  '# object',
  '',
  'An object.',
  '',
  '---',
  '',
  'For example, one object.',
  '',
  defaultQuestion,
  '',
].join('\n');

async function makeTempDir(): Promise<string> {
  const dir = await mkdtemp(join(tmpdir(), 'definit-db-vis-'));
  tempDirs.push(dir);
  return dir;
}

async function writeDefinition(defsRoot: string, relPath: string, content: string): Promise<void> {
  const filePath = join(defsRoot, `${relPath}.md`);
  const embedded = content.includes(':::question')
    ? content
    : `${content.trimEnd()}\n\n---\n\nFor example, one item.\n\n${defaultQuestion}\n`;
  await mkdir(join(filePath, '..'), { recursive: true });
  await writeFile(filePath, embedded, 'utf8');
}

afterEach(async () => {
  await Promise.all(tempDirs.splice(0).map((dir) => rm(dir, { recursive: true, force: true })));
});

describe('gen-data script', () => {
  it('generates defs.json from markdown input', async () => {
    const root = await makeTempDir();
    const defsRoot = join(root, 'definitions');
    const indexPath = join(root, 'index.md');
    const outPath = join(root, 'out', 'defs.json');

    await writeFile(
      indexPath,
      ['- [object](mathematics/object)', '- [set](mathematics/set)'].join('\n'),
      'utf8',
    );
    await writeDefinition(defsRoot, 'mathematics/object', '# object\n\nAn object.\n');
    await writeDefinition(
      defsRoot,
      'mathematics/set',
      '# set\n\nA [set](mathematics/set) is a collection of [object](mathematics/object).\n',
    );

    const { graph } = await generateData({ indexPath, defsRoot, outPath });
    const saved = JSON.parse(await readFile(outPath, 'utf8')) as DefGraph;

    expect(graph.nodes).toHaveLength(2);
    expect(saved.nodes.map((node) => node.id)).toEqual(['mathematics/object', 'mathematics/set']);
    expect(saved.edges).toEqual([{ source: 'mathematics/set', target: 'mathematics/object' }]);
  });
  it('includes groups parsed from the md database groups.md', async () => {
    const root = await makeTempDir();
    const defsRoot = join(root, 'definitions');
    const indexPath = join(root, 'index.md');
    const groupsPath = join(root, 'groups.md');
    const outPath = join(root, 'out', 'defs.json');

    await writeFile(
      indexPath,
      ['- [object](mathematics/object)', '- [set](mathematics/set)'].join('\n'),
      'utf8',
    );
    await writeDefinition(defsRoot, 'mathematics/object', '# object\n\nAn object.\n');
    await writeDefinition(
      defsRoot,
      'mathematics/set',
      '# set\n\nA [set](mathematics/set) is a collection of [object](mathematics/object).\n',
    );
    await writeFile(
      groupsPath,
      [
        '# Definition Groups',
        '',
        '## Data Structures and Algorithms',
        '',
        '- [object](mathematics/object)',
        '- [set](mathematics/set)',
        '- [ghost](mathematics/ghost)',
        '',
      ].join('\n'),
      'utf8',
    );

    const { graph } = await generateData({ indexPath, defsRoot, groupsPath, outPath });
    expect(graph.groups).toEqual([
      {
        id: 'data_structures_and_algorithms',
        name: 'Data Structures and Algorithms',
        definitions: ['mathematics/object', 'mathematics/set'],
      },
    ]);
  });
  it('produces no groups when groups.md is missing', async () => {
    const root = await makeTempDir();
    const defsRoot = join(root, 'definitions');
    const indexPath = join(root, 'index.md');
    const groupsPath = join(root, 'groups.md');
    const outPath = join(root, 'out', 'defs.json');

    await writeFile(
      indexPath,
      ['- [object](mathematics/object)'].join('\n'),
      'utf8',
    );
    await writeDefinition(defsRoot, 'mathematics/object', '# object\n\nAn object.\n');

    const { graph } = await generateData({ indexPath, defsRoot, groupsPath, outPath });
    expect(graph.groups).toEqual([]);
  });
  it('extracts aliases from the serialized heading', () => {
    expect(extractAliases('# trie\n\nA tree.')).toEqual([]);
    expect(extractAliases('# trie (prefix tree, digital tree)\n\nA tree.')).toEqual([
      'prefix tree',
      'digital tree',
    ]);
    expect(extractAliases('# logarithmic complexity (logarithmic time, O(log n))\n\nDesc.')).toEqual([
      'logarithmic time',
      'O(log n)',
    ]);
    expect(extractAliases('# pi (π)\n\nDesc.')).toEqual(['π']);
    expect(extractAliases('(no leading heading)\n\nDesc.')).toEqual([]);
  });
  it('throws on cyclic dependencies in generated data', async () => {
    const root = await makeTempDir();
    const defsRoot = join(root, 'definitions');
    const indexPath = join(root, 'index.md');
    const outPath = join(root, 'out', 'defs.json');

    await writeFile(
      indexPath,
      ['- [alpha](mathematics/alpha)', '- [beta](mathematics/beta)'].join('\n'),
      'utf8',
    );
    await writeDefinition(defsRoot, 'mathematics/alpha', '# alpha\n\nSee [beta](mathematics/beta).\n');
    await writeDefinition(defsRoot, 'mathematics/beta', '# beta\n\nSee [alpha](mathematics/alpha).\n');

    await expect(generateData({ indexPath, defsRoot, outPath })).rejects.toThrow(/Cycle detected/i);
  });
  it('parses an embedded question and strips it from display content', () => {
    const parsed = parseQuestion(validContent, 'mathematics/object');

    expect(parsed.content).not.toContain(':::question');
    expect(parsed.content).toContain('For example, one object.');
    expect(parsed.question).toEqual({
      text: 'What is shown in this example?',
      options: ['One', 'Two', 'Three', 'Four'],
      correct: 0,
    });
  });
  it('attaches embedded questions and extracts dependencies from them', async () => {
    const root = await makeTempDir();
    const defsRoot = join(root, 'definitions');
    const indexPath = join(root, 'index.md');
    const outPath = join(root, 'out', 'defs.json');

    await writeFile(
      indexPath,
      ['- [object](mathematics/object)', '- [result](mathematics/result)'].join('\n'),
      'utf8',
    );
    await writeDefinition(defsRoot, 'mathematics/object', '# object\n\nAn object.\n');
    await writeDefinition(
      defsRoot,
      'mathematics/result',
      [
        '# result',
        '',
        'A result of a process.',
        '',
        '---',
        '',
        'For example, adding 2 and 3.',
        '',
        ':::question',
        'When is 5 produced by adding 2 and 3?',
        '- A) Before the process starts',
        '- B) At the end, when the process is finished',
        '- C) Never',
        '- D) Only for [objects](mathematics/object)',
        'Correct: B',
        ':::',
        '',
      ].join('\n'),
    );

    const { graph } = await generateData({ indexPath, defsRoot, outPath });
    const result = graph.nodes.find((node) => node.id === 'mathematics/result');

    expect(result?.content).not.toContain(':::question');
    expect(result?.content).toContain('For example, adding 2 and 3.');
    expect(result?.question).toEqual({
      text: 'When is 5 produced by adding 2 and 3?',
      options: [
        'Before the process starts',
        'At the end, when the process is finished',
        'Never',
        'Only for [objects](mathematics/object)',
      ],
      correct: 1,
    });
    expect(result?.deps).toEqual(['mathematics/object']);
    expect(graph.edges).toEqual([{ source: 'mathematics/result', target: 'mathematics/object' }]);
  });
  it.each([
    ['missing block', validContent.replace(/:::question[\s\S]*:::\n?/, '')],
    ['multiple blocks', `${validContent}\n${defaultQuestion}`],
    ['missing example separator', validContent.replace('\n---\n', '\n')],
    ['trailing prose', `${validContent}Trailing prose\n`],
    ['option order', validContent.replace('- A) One\n- B) Two', '- B) Two\n- A) One')],
    ['duplicate options', validContent.replace('- B) Two', '- B) One')],
    ['empty option', validContent.replace('- B) Two', '- B) ')],
    ['missing correct answer', validContent.replace('Correct: A\n', '')],
  ])('rejects a question with %s', (_name, content) => {
    expect(() => parseQuestion(content, 'mathematics/object')).toThrow(/mathematics\/object/);
  });
  it('fails data generation when a definition has no embedded question', async () => {
    const root = await makeTempDir();
    const defsRoot = join(root, 'definitions');
    const indexPath = join(root, 'index.md');
    const outPath = join(root, 'out', 'defs.json');

    await writeFile(indexPath, '- [object](mathematics/object)\n', 'utf8');
    await writeDefinition(defsRoot, 'mathematics/object', '# object\n\nAn object.\n');
    await writeFile(join(defsRoot, 'mathematics/object.md'), '# object\n\nAn object.\n', 'utf8');

    await expect(generateData({ indexPath, defsRoot, outPath })).rejects.toThrow(/missing :::question/);
  });
});

import { mkdtemp, readFile, rm, writeFile, mkdir } from 'node:fs/promises';
import { join } from 'node:path';
import { tmpdir } from 'node:os';

import { afterEach, describe, expect, it } from 'vitest';

import { extractAliases, generateData, parseQuestions } from '../../scripts/gen-data.mjs';
import type { DefGraph } from '../../src/types';

const tempDirs: string[] = [];

async function makeTempDir(): Promise<string> {
  const dir = await mkdtemp(join(tmpdir(), 'definit-db-vis-'));
  tempDirs.push(dir);
  return dir;
}

async function writeDefinition(defsRoot: string, relPath: string, content: string): Promise<void> {
  const filePath = join(defsRoot, `${relPath}.md`);
  await mkdir(join(filePath, '..'), { recursive: true });
  await writeFile(filePath, content, 'utf8');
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
  it('attaches ABCD questions parsed from questions.md to the nodes', async () => {
    const root = await makeTempDir();
    const defsRoot = join(root, 'definitions');
    const indexPath = join(root, 'index.md');
    const questionsPath = join(root, 'questions.md');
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
      '# result\n\nA [result](mathematics/result) of a process. See [object](mathematics/object).\n',
    );
    await writeFile(
      questionsPath,
      [
        '# Questions',
        '',
        '## mathematics/result',
        '',
        'When is 5 the [result](mathematics/result) of adding 2 and 3?',
        '',
        '- A) Before the process starts',
        '- B) At the end, when the process is finished',
        '- C) Never',
        '- D) Only for [objects](mathematics/object)',
        '',
        'Correct: B',
        '',
      ].join('\n'),
      'utf8',
    );

    const { graph } = await generateData({ indexPath, defsRoot, questionsPath, outPath });

    expect(graph.nodes.find((n) => n.id === 'mathematics/object')?.question).toBeUndefined();
    expect(graph.nodes.find((n) => n.id === 'mathematics/result')?.question).toEqual({
      text: 'When is 5 the [result](mathematics/result) of adding 2 and 3?',
      options: [
        'Before the process starts',
        'At the end, when the process is finished',
        'Never',
        'Only for [objects](mathematics/object)',
      ],
      correct: 1,
    });
  });
  it('parses questions and skips unknown definition ids', () => {
    const md = [
      '# Questions',
      '',
      '## mathematics/object',
      '',
      'What is an object?',
      '',
      '- A) One',
      '- B) Two',
      '- C) Three',
      '- D) Four',
      '',
      'Correct: A',
      '',
      '## mathematics/unknown',
      '',
      'Skipped?',
      '',
      '- A) One',
      '- B) Two',
      '- C) Three',
      '- D) Four',
      '',
      'Correct: B',
      '',
    ].join('\n');

    const questions = parseQuestions(md, new Set(['mathematics/object']));
    expect(Object.keys(questions)).toEqual(['mathematics/object']);
    expect(questions['mathematics/object'].correct).toBe(0);
    expect(questions['mathematics/object'].options).toHaveLength(4);
  });
});
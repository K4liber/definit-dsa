import { describe, expect, it } from 'vitest';

import defs from '../../../docs/defs.json';
import type { DefGraph, DefNode, Pos } from '../../src/types';
import {
  buildFieldGroups,
  buildRaw,
  computeGroupStats,
  computeStats,
  computeStateShares,
  computeTrackSet,
  computeVisibleSet,
  effectiveState,
  groupEarlierLevels,
  GROUPED_LEVELS_ID,
  isDefaultTrackFilters,
  learnStateForNode,
  levelProgress,
  nodeMatchesQuery,
  normalizeId,
  prerequisiteClosure,
  radialLayout,
  referencesClosure,
  renderMdToHtml,
  renderGraph,
  ringSegments,
  RING_SEGMENT_GAP,
  selectNextReady,
} from '../../src/lib/graph';

describe('groupEarlierLevels', () => {
  it('groups earlier prerequisites once per dependent without changing readiness', () => {
    const raw = buildRaw(makeGraph());
    const learned = new Set(['math/root_a', 'math/root_b']);
    const view = groupEarlierLevels(raw.def, raw.def, 1, 1, learned);
    expect(view.groupedCount).toBe(2);
    expect(view.edges.filter((e) => e.source === 'cs/compound')).toEqual([
      { source: 'cs/compound', target: GROUPED_LEVELS_ID, active: true },
    ]);
    expect(view.edges).toContainEqual({ source: 'math/target', target: 'math/mid', active: false });
    expect(selectNextReady(raw, raw.def, learned)).toBe('cs/compound');
    expect(groupEarlierLevels(raw.def, raw.def, undefined, 5, learned).nodes).toEqual(raw.def.nodes);
  });

  it('never groups a partially learned level even when its unlearned nodes are hidden', () => {
    const raw = buildRaw(makeGraph());
    const learned = new Set(['math/root_a', 'math/root_b', 'math/mid']);
    const graph = renderGraph(raw, learned);
    const view = groupEarlierLevels(graph, raw.def, 2, 0, learned);
    expect(view.groupedCount).toBe(2);
    expect(view.nodes.map((n) => n.id)).toEqual(['math/mid']);
    expect(view.edges).toEqual([{ source: 'math/mid', target: GROUPED_LEVELS_ID, active: true }]);
  });
});

function makeGraph(): DefGraph {
  return {
    nodes: [
      {
        id: 'math/root_a',
        title: 'root_a',
        deps: [],
        content: '',
      },
      {
        id: 'math/root_b',
        title: 'root_b',
        deps: [],
        content: '',
      },
      {
        id: 'math/mid',
        title: 'mid',
        deps: ['math/root_a'],
        content: '',
      },
      {
        id: 'math/target',
        title: 'target',
        deps: ['math/mid'],
        content: '',
      },
      {
        id: 'cs/compound',
        title: 'compound',
        deps: ['math/root_a', 'math/root_b'],
        content: '',
      },
    ],
    edges: [
      { source: 'math/mid', target: 'math/root_a' },
      { source: 'math/target', target: 'math/mid' },
      { source: 'cs/compound', target: 'math/root_a' },
      { source: 'cs/compound', target: 'math/root_b' },
    ],
    groups: [
      {
        id: 'group_math',
        name: 'Mathematics',
        definitions: ['math/root_a', 'math/root_b', 'math/mid', 'math/target'],
      },
    ],
  };
}

function makeTreeGraph(): DefGraph {
  return {
    nodes: [
      {
        id: 'math/root_a',
        title: 'root_a',
        deps: [],
        content: '',
      },
      {
        id: 'math/root_b',
        title: 'root_b',
        deps: [],
        content: '',
      },
      {
        id: 'math/mid',
        title: 'mid',
        deps: ['math/root_a'],
        content: '',
      },
      {
        id: 'math/analysis_ready_a',
        title: 'alpha ready',
        deps: [],
        content: '',
      },
      {
        id: 'math/analysis_ready_z',
        title: 'zeta ready',
        deps: [],
        content: '',
      },
      {
        id: 'math/analysis_learned',
        title: 'learned leaf',
        deps: [],
        content: '',
      },
      {
        id: 'math/analysis_preready',
        title: 'pre ready leaf',
        deps: ['math/root_a', 'math/root_b'],
        content: '',
      },
      {
        id: 'math/analysis_notready',
        title: 'not ready leaf',
        deps: ['math/mid'],
        content: '',
      },
      {
        id: 'cs/algo',
        title: 'algo',
        deps: ['math/root_a'],
        content: '',
      },
    ],
    edges: [
      { source: 'math/mid', target: 'math/root_a' },
      { source: 'math/analysis_preready', target: 'math/root_a' },
      { source: 'math/analysis_preready', target: 'math/root_b' },
      { source: 'math/analysis_notready', target: 'math/mid' },
      { source: 'cs/algo', target: 'math/root_a' },
    ],
  };
}

describe('radial layout', () => {
  it.each([[0, 9], [0, 10], [1, 32]])('spaces level %i evenly around the full ring with %i nodes', (level, count) => {
    const nodes = Array.from({ length: count }, (_, i) => ({
      id: `node-${i}`, level, title: i % 2 ? 'a' : 'computational_state', deps: [], content: '',
    }));
    const layout = radialLayout({ nodes, edges: [] }, 800, 600);
    const points = [...layout.pos.values()];
    const angle = ({ x, y }: typeof points[number]) => Math.atan2(y - layout.cy, x - layout.cx);
    points.sort((a, b) => angle(a) - angle(b));

    expect(points).toHaveLength(count);
    points.forEach((p, i) => {
      const next = points[(i + 1) % count];
      const gap = angle(next) - angle(p) + (i === count - 1 ? 2 * Math.PI : 0);
      expect(gap).toBeCloseTo(2 * Math.PI / count, 10);
      expect(Math.hypot(next.x - p.x, next.y - p.y)).toBeGreaterThan(32);
      expect(Math.hypot(p.x - layout.cx, p.y - layout.cy)).toBeCloseTo(layout.base + level * layout.ringGap);
    });
  });
});

describe('progress ring', () => {
  const angleOf = (p: Pos, center: Pos) => Math.atan2(p.y - center.y, p.x - center.x);

  /** Angles are compared around the circle: atan2 reports 3π/2 as -π/2. */
  const expectAngle = (actual: number, expected: number) =>
    expect(Math.atan2(Math.sin(actual - expected), Math.cos(actual - expected))).toBeCloseTo(0, 3);

  /** Start and end point of every arc of a segment, in drawing order. */
  const arcsOf = (d: string): Array<[Pos, Pos]> => {
    // `M x,y A r,r 0 0 1 x,y M x,y A …`: each arc starts with a move and ends after the sweep flag.
    const points = d.match(/(?:M| 1 )(-?\d+\.?\d*),(-?\d+\.?\d*)/g)!.map((point) => {
      const [x, y] = point.replace(/^(M| 1 )/, '').split(',').map(Number);
      return { x, y } as Pos;
    });
    return points.reduce<Array<[Pos, Pos]>>((arcs, _, i) => (i % 2 ? arcs : [...arcs, [points[i], points[i + 1]]]), []);
  };

  /** `count` definitions alone on the level 0 ring. */
  const ringOf = (count: number) => {
    const nodes: DefNode[] = Array.from({ length: count }, (_, i) => ({ id: `n${i}`, title: 'a', deps: [], content: '' }));
    const layout = radialLayout({ nodes, edges: [] }, 800, 600);
    return { nodes, layout, center: { x: layout.cx, y: layout.cy } as Pos, r: layout.base };
  };

  it.each([1, 2, 3, 12])('gives each of %i nodes the ring from halfway to its neighbours', (count) => {
    const { nodes, layout, center, r } = ringOf(count);
    // Half the way to the neighbour: the whole ring for a lone node.
    const half = count === 1 ? Math.PI : Math.PI / count;
    const segments = ringSegments(nodes, layout.pos, center, r);
    expect(segments.map((segment) => segment.id).sort()).toEqual(nodes.map((node) => node.id).sort());

    for (const { id, d } of segments) {
      const node = angleOf(layout.pos.get(id)!, center);
      // An arc on each side of the node.
      const arcs = arcsOf(d);
      expect(arcs).toHaveLength(2);
      const [left, right] = arcs;
      expectAngle(angleOf(left[0], center), node - half);
      expectAngle(angleOf(right[1], center), node + half);
      // The node itself keeps a clear stretch of ring for its outline.
      const clear = Math.min(RING_SEGMENT_GAP / r, half / 2);
      expectAngle(angleOf(left[1], center), node - clear);
      expectAngle(angleOf(right[0], center), node + clear);
    }
  });

  it('skips nodes without a position and returns nothing for an empty ring', () => {
    const { nodes, layout, center, r } = ringOf(3);
    const withHidden = [...nodes, { id: 'hidden', title: 'hidden', deps: [], content: '' }];
    expect(ringSegments(withHidden, layout.pos, center, r).map((segment) => segment.id).sort()).toEqual(['n0', 'n1', 'n2']);
    expect(ringSegments([], layout.pos, center, r)).toEqual([]);
  });

  it('counts the learned and ready definitions of a track level', () => {
    const raw = buildRaw(makeTreeGraph());
    const learned = new Set(['math/root_a']);

    // Level 1: nothing learned, two ready, and one blocked by the unlearned root_b.
    expect(levelProgress(raw.def, 1, learned)).toEqual({
      count: 0,
      total: 2,
      remaining: [raw.byId.get('cs/algo'), raw.byId.get('math/mid')],
    });
    // Level 0: root_a learned, the other four ready and listed by id.
    const level0 = levelProgress(raw.def, 0, learned);
    expect(level0.count).toBe(1);
    expect(level0.total).toBe(5);
    expect(level0.remaining.map((n) => n.id)).toEqual([
      'math/analysis_learned',
      'math/analysis_ready_a',
      'math/analysis_ready_z',
      'math/root_b',
    ]);
  });
});

describe('graph helpers', () => {
  it('normalizes ids for search and matching', () => {
    expect(normalizeId('  Fibonacci Number!? / Intro  ')).toBe('fibonacci_number_/_intro');
  });

  it('preserves full deps and absolute levels on the rendered graph after filtering', () => {
    const raw = buildRaw(makeGraph());
    const rendered = renderGraph(raw, new Set(['math/mid', 'math/target']));
    const byId = new Map(rendered.nodes.map((node) => [node.id, node] as const));

    // Only edges between visible nodes are drawn.
    expect(rendered.edges).toEqual([{ source: 'math/target', target: 'math/mid' }]);

    // A hidden prerequisite still blocks learning: deps are NEVER truncated
    // to the visible subgraph.
    expect(byId.get('math/mid')?.deps).toEqual(['math/root_a']);

    // Levels stay absolute (db-wide) instead of collapsing onto inner rings.
    expect(byId.get('math/mid')?.level).toBe(1);
    expect(byId.get('math/mid')?.absLevel).toBe(1);
    expect(byId.get('math/target')?.level).toBe(2);
    expect(byId.get('math/target')?.absLevel).toBe(2);
  });

  it('recomputes readiness when a definition becomes unlearned', () => {
    const raw = buildRaw(makeGraph());
    const mid = raw.byId.get('math/mid')!;
    const learned = new Set(['math/root_a', 'math/mid']);

    expect(learnStateForNode(mid, learned)).toBe('learned');
    learned.delete('math/mid');
    expect(learnStateForNode(mid, learned)).toBe('ready');
    learned.delete('math/root_a');
    expect(learnStateForNode(mid, learned)).toBe('not-ready');
  });

  it('keeps a definition not-ready while a hidden prerequisite is unlearned', () => {
    const raw = buildRaw(makeGraph());

    // math/target depends on math/mid -> math/root_a. Hide the unlearned
    // root_a from the view entirely.
    const rendered = renderGraph(raw, new Set(['math/mid', 'math/target']));

    // Even though root_a is invisible, target must not become ready:
    // its full dependency chain (via mid) still contains unlearned root_a.
    expect(learnStateForNode(rendered.nodes.find((n) => n.id === 'math/target')!, new Set())).toBe(
      'not-ready',
    );
    // With everything below learned, target becomes ready — deps intact.
    const learnedAll = new Set(['math/root_a', 'math/mid']);
    expect(
      learnStateForNode(rendered.nodes.find((n) => n.id === 'math/target')!, learnedAll),
    ).toBe('ready');
  });

  it('marks partially unlocked nodes as pre-ready through the visible set', () => {
    const raw = buildRaw(makeGraph());
    const rendered = renderGraph(raw, new Set(['math/root_a', 'math/root_b', 'cs/compound']));
    const visible = computeVisibleSet(rendered, new Set(['math/root_a']));
    const compound = rendered.nodes.find((node) => node.id === 'cs/compound');

    expect(visible.has('cs/compound')).toBe(true);
    expect(compound).toBeTruthy();
    expect(effectiveState(compound!, new Set(['math/root_a']), visible)).toBe('pre-ready');
  });

  it('returns the prerequisite closure including the selected node', () => {
    const raw = buildRaw(makeGraph());

    expect(Array.from(prerequisiteClosure(raw, 'math/target')).sort()).toEqual([
      'math/mid',
      'math/root_a',
      'math/target',
    ]);
  });

  it('computes the references closure (all definitions the seeds reference)', () => {
    const raw = buildRaw(makeGraph());

    expect(Array.from(referencesClosure(raw, ['math/root_a'])).sort()).toEqual(['math/root_a']);
    expect(Array.from(referencesClosure(raw, ['math/target'])).sort()).toEqual([
      'math/mid',
      'math/root_a',
      'math/target',
    ]);
  });

  it('computes the track set from groups, extra definitions and references', () => {
    const raw = buildRaw(makeGraph());

    // Group only, no references: exactly the group members.
    expect(
      Array.from(
        computeTrackSet(raw, {
          includeReferences: false,
          groupIds: ['group_math'],
          definitionIds: [],
        }),
      ).sort(),
    ).toEqual(['math/mid', 'math/root_a', 'math/root_b', 'math/target']);

    // Extra definition pulls in that node itself, no more.
    expect(
      Array.from(
        computeTrackSet(raw, {
          includeReferences: false,
          groupIds: [],
          definitionIds: ['cs/compound'],
        }),
      ).sort(),
    ).toEqual(['cs/compound']);

    // With references: everything the seed references is included —
    // the basic definitions to learn first.
    expect(
      Array.from(
        computeTrackSet(raw, {
          includeReferences: true,
          groupIds: [],
          definitionIds: ['cs/compound'],
        }),
      ).sort(),
    ).toEqual(['cs/compound', 'math/root_a', 'math/root_b']);

    // math/target references math/mid which references math/root_a: the whole chain.
    expect(
      Array.from(
        computeTrackSet(raw, {
          includeReferences: true,
          groupIds: [],
          definitionIds: ['math/target'],
        }),
      ).sort(),
    ).toEqual(['math/mid', 'math/root_a', 'math/target']);

    // Unknown group and definition ids are ignored.
    expect(
      Array.from(
        computeTrackSet(raw, {
          includeReferences: false,
          groupIds: ['ghost'],
          definitionIds: ['ghost/id'],
        }),
      ),
    ).toEqual([]);
  });

  it('detects default track filters', () => {
    const defaults = { includeReferences: true, groupIds: ['group_math'], definitionIds: [] };

    expect(isDefaultTrackFilters(defaults, defaults)).toBe(true);
    expect(
      isDefaultTrackFilters({ ...defaults, includeReferences: false }, defaults),
    ).toBe(false);
    expect(isDefaultTrackFilters({ ...defaults, definitionIds: ['cs/compound'] }, defaults)).toBe(
      false,
    );
    // Order-insensitive comparison of the id lists.
    expect(isDefaultTrackFilters({ ...defaults, groupIds: ['group_math'] }, defaults)).toBe(true);
  });

  it('matches search queries against id, title and aliases', () => {
    const node = {
      id: 'cs/depth_first_search',
      title: 'depth_first_search',
      aliases: ['DFS', 'depth first search'],
      deps: [],
      content: '',
    };

    expect(nodeMatchesQuery(node, 'depth')).toBe(true);
    expect(nodeMatchesQuery(node, 'cs/depth')).toBe(true);
    expect(nodeMatchesQuery(node, 'dfs')).toBe(true);
    expect(nodeMatchesQuery(node, 'depth first')).toBe(true);
    expect(nodeMatchesQuery(node, 'breadth')).toBe(false);
    expect(nodeMatchesQuery(node, '')).toBe(false);
  });

  it('selects the next ready definition using rendered levels and stable ordering', () => {
    const raw = buildRaw(makeGraph());
    const rendered = renderGraph(raw, new Set(['math/root_a', 'math/root_b', 'math/mid']));

    expect(selectNextReady(raw, rendered, new Set(['math/root_a']))).toBe('math/root_b');
    expect(selectNextReady(raw, rendered, new Set(['math/root_a', 'math/root_b']))).toBe('math/mid');
  });

  it('groups definitions by field and sorts them by state, level, and title', () => {
    const raw = buildRaw(makeTreeGraph());
    const rendered = renderGraph(raw, null);
    const { groups } = buildFieldGroups(raw, rendered, new Set(['math/root_a', 'math/analysis_learned']));

    expect(groups.map((group) => group.field)).toEqual(['cs', 'math']);

    const computerScience = groups.find((group) => group.field === 'cs');
    expect(computerScience?.definitions.map((def) => def.id)).toEqual(['cs/algo']);

    const mathematics = groups.find((group) => group.field === 'math');
    expect(mathematics?.definitions.map((def) => def.id)).toEqual([
      'math/analysis_ready_a',
      'math/root_b',
      'math/analysis_ready_z',
      'math/mid',
      'math/analysis_learned',
      'math/root_a',
      'math/analysis_preready',
      'math/analysis_notready',
    ]);
  });

  it('computes progress stats for learned definitions, unlocked edges, and completed levels', () => {
    const raw = buildRaw(makeGraph());
    const rendered = renderGraph(raw, null);
    const stats = computeStats(rendered, new Set(['math/root_a', 'math/root_b']));

    expect(stats).toEqual({
      totalDefs: 5,
      learnedDefs: 2,
      totalEdges: 4,
      unlockedEdges: 3,
      totalLevels: 3,
      completedLevels: 1,
    });
  });

  it('requires shared and indirect prerequisites for every learned group', () => {
    const graph = makeGraph();
    graph.groups = [
      { id: 'a', name: 'A', definitions: ['math/target'] },
      { id: 'b', name: 'B', definitions: ['cs/compound'] },
    ];
    const raw = buildRaw(graph);
    const learned = new Set(['math/target', 'math/mid', 'cs/compound']);
    expect(computeGroupStats(raw, learned)).toEqual({ learnedGroups: 0, totalGroups: 2 });
    learned.add('math/root_a');
    expect(computeGroupStats(raw, learned).learnedGroups).toBe(1);
    learned.add('math/root_b');
    expect(computeGroupStats(raw, learned).learnedGroups).toBe(2);
  });

  it('computes the share of definitions per learning state for the progress bar', () => {
    const raw = buildRaw(makeTreeGraph());
    const rendered = renderGraph(raw, null);

    // Nothing learned: only the definitions without dependencies are ready.
    expect(computeStateShares(rendered, new Set())).toEqual([
      { state: 'learned', count: 0, fraction: 0 },
      { state: 'ready', count: 5, fraction: 5 / 9 },
      { state: 'pre-ready', count: 0, fraction: 0 },
      { state: 'not-ready', count: 4, fraction: 4 / 9 },
    ]);

    // With root_a learned, analysis_preready has one of its two prerequisites
    // learned: it is pre-ready, like the node color on the graph.
    expect(computeStateShares(rendered, new Set(['math/root_a']))).toEqual([
      { state: 'learned', count: 1, fraction: 1 / 9 },
      { state: 'ready', count: 6, fraction: 6 / 9 },
      { state: 'pre-ready', count: 1, fraction: 1 / 9 },
      { state: 'not-ready', count: 1, fraction: 1 / 9 },
    ]);

    // No graph yet (data not loaded) or an empty track: nothing to show.
    const empty = [
      { state: 'learned', count: 0, fraction: 0 },
      { state: 'ready', count: 0, fraction: 0 },
      { state: 'pre-ready', count: 0, fraction: 0 },
      { state: 'not-ready', count: 0, fraction: 0 },
    ];
    expect(computeStateShares(null, new Set())).toEqual(empty);
    expect(computeStateShares({ nodes: [], edges: [] }, new Set())).toEqual(empty);
  });

  it('renders dependency links as clickable spans in definition HTML', () => {
    const renderedNodes = (defs as DefGraph).nodes;
    const nAryTree = renderedNodes.find((node) => node.id === 'mathematics/n_ary_tree');

    expect(nAryTree).toBeTruthy();

    const html = renderMdToHtml(nAryTree!.content, nAryTree!.deps, renderedNodes);

    expect(html).toContain('data-dep="mathematics/tree"');
    expect(html).toContain('>tree<');
    expect(html).toContain('data-dep="mathematics/node"');
  });
});
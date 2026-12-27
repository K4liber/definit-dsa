import * as d3 from 'd3';
import type { DefGraph, DefNode, FieldGroup, LearnState, Pos, Raw } from '../types';
import { COLOR_NOT_READY, COLOR_PRE_READY, COLOR_READY, COLOR_LEARNED } from './constants';

/* ------------------------------------------------------------------ */
/*  Utility helpers                                                    */
/* ------------------------------------------------------------------ */

export function normalizeId(s: string): string {
  return s
    .trim()
    .toLowerCase()
    .replace(/\s+/g, '_')
    .replace(/[^a-z0-9_\-\/]/g, '');
}

export function fieldOfId(id: string): string {
  return id.split('/')[0] ?? '';
}

function hash01(s: string): number {
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return (h >>> 0) / 0xffffffff;
}

function textWidthPx(text: string): number {
  return Math.max(24, text.length * 7.2);
}

/* ------------------------------------------------------------------ */
/*  Learn state                                                        */
/* ------------------------------------------------------------------ */

export function learnStateForNode(n: DefNode, learned: Set<string>): LearnState {
  if (learned.has(n.id)) return 'learned';
  const deps = n.deps ?? [];
  if (deps.every((d) => learned.has(d))) return 'ready';
  return 'not-ready';
}

export function colorForLearnState(s: LearnState): string {
  if (s === 'learned') return COLOR_LEARNED;
  if (s === 'ready') return COLOR_READY;
  if (s === 'pre-ready') return COLOR_PRE_READY;
  return COLOR_NOT_READY;
}

export function learnStateRank(s: LearnState): number {
  if (s === 'ready') return 0;
  if (s === 'learned') return 1;
  if (s === 'pre-ready') return 2;
  return 3;
}

/* ------------------------------------------------------------------ */
/*  Visible-set computation (nodes with at least one "on" incoming edge) */
/* ------------------------------------------------------------------ */

export function computeVisibleSet(graph: DefGraph, learned: Set<string>): Set<string> {
  const visible = new Set<string>();
  const byId = new Map(graph.nodes.map((n) => [n.id, n] as const));

  for (const e of graph.edges) {
    const prereq = byId.get(e.target);
    if (!prereq) continue;
    if (learnStateForNode(prereq, learned) !== 'learned') continue;

    const dep = byId.get(e.source);
    if (!dep) continue;
    if (learnStateForNode(dep, learned) === 'not-ready') visible.add(dep.id);
  }
  return visible;
}

export function effectiveState(n: DefNode, learned: Set<string>, visibleSet: Set<string>): LearnState {
  const base = learnStateForNode(n, learned);
  return base === 'not-ready' && visibleSet.has(n.id) ? 'pre-ready' : base;
}

/* ------------------------------------------------------------------ */
/*  Level computation                                                 */
/* ------------------------------------------------------------------ */

export function computeLevels(nodes: DefNode[]): void {
  const byId = new Map(nodes.map((n) => [n.id, n] as const));
  const visiting = new Set<string>();
  const visited = new Set<string>();

  const dfs = (id: string): number => {
    const n = byId.get(id);
    if (!n) return 0;
    if (visited.has(id)) return n.level ?? 0;
    if (visiting.has(id)) return 0;

    visiting.add(id);
    let level = 0;
    for (const depId of n.deps ?? []) {
      if (!byId.has(depId)) continue;
      level = Math.max(level, 1 + dfs(depId));
    }
    visiting.delete(id);
    visited.add(id);
    n.level = level;
    return level;
  };

  for (const n of nodes) dfs(n.id);
}

/* ------------------------------------------------------------------ */
/*  Build Raw from DefGraph                                            */
/* ------------------------------------------------------------------ */

export function buildRaw(def: DefGraph): Raw {
  // Absolute levels are computed once on the full database graph and stay
  // stable regardless of any later view filtering. `renderGraph` preserves
  // them (node spread) while recomputing the view-relative `level` used for
  // the ring layout.
  computeLevels(def.nodes);
  for (const n of def.nodes) n.absLevel = n.level ?? 0;

  const byId = new Map(def.nodes.map((n) => [n.id, n] as const));

  const fieldsSet = new Set<string>();
  for (const n of def.nodes) {
    const field = fieldOfId(n.id);
    if (field) fieldsSet.add(field);
  }
  const fields = Array.from(fieldsSet).sort();

  return { def, byId, fields };
}

/* ------------------------------------------------------------------ */
/*  renderGraph – project the full graph with visibility filtering    */
/* ------------------------------------------------------------------ */

export function renderGraph(raw: Raw, includedIds: Set<string> | null): DefGraph {
  const isIncluded = (id: string) => (!includedIds ? true : includedIds.has(id));

  // Full-database deps are deliberately preserved on every node: readiness
  // semantics must never depend on which nodes are currently visible. A
  // prerequisite hidden by a filter still blocks learning, so `learnStateForNode`
  // must always see the complete dependency set.
  //
  // Ring placement uses the absolute database level (`absLevel`, computed once
  // in `buildRaw`), so a definition keeps its radial distance from the core
  // regardless of filtering. Levels are NOT recomputed here.
  const nodes = raw.def.nodes
    .filter((n) => isIncluded(n.id))
    .map((n) => ({ ...n, level: n.absLevel ?? 0 }));

  const nodeSet = new Set(nodes.map((n) => n.id));
  const edges = raw.def.edges
    .filter((e) => nodeSet.has(e.source) && nodeSet.has(e.target))
    .map((e) => ({ ...e }));

  return { nodes, edges };
}

// Only the drawing is grouped. Focus, progress and prerequisites use the original graph.
export const GROUPED_LEVELS_ID = 'grouped-levels';

export function groupEarlierLevels(
  graph: DefGraph,
  track: DefGraph,
  focusLevel: number | undefined,
  recentLevels: number,
  learned: Set<string>,
) {
  // Hidden, unlearned definitions still prevent their track level from being complete.
  const incomplete = new Set(track.nodes.filter((n) => !learned.has(n.id)).map((n) => n.level ?? 0));
  const current = focusLevel ?? Math.max(0, ...track.nodes.map((n) => n.level ?? 0));
  const cutoff = recentLevels === 0 ? Infinity : current - recentLevels + 1;
  const grouped = new Set<string>();
  const levels = new Set<number>();
  for (const n of graph.nodes) {
    const level = n.level ?? 0;
    if (level < cutoff && !incomplete.has(level)) {
      grouped.add(n.id);
      levels.add(level);
    }
  }
  const nodes = graph.nodes.filter((n) => !grouped.has(n.id));
  const firstLevel = grouped.size && nodes.length ? Math.min(...nodes.map((n) => n.level ?? 0)) : 0;
  const edges: Array<{ source: string; target: string; active: boolean }> = [];
  const seen = new Set<string>();
  for (const edge of graph.edges) {
    const source = grouped.has(edge.source) ? GROUPED_LEVELS_ID : edge.source;
    const target = grouped.has(edge.target) ? GROUPED_LEVELS_ID : edge.target;
    const key = `${source}->${target}`;
    if (source === target || seen.has(key)) continue;
    seen.add(key);
    edges.push({ source, target, active: learned.has(edge.target) });
  }
  return { nodes, edges, groupedCount: grouped.size, levels, firstLevel };
}

/* ------------------------------------------------------------------ */
/*  Recompute included set from ready nodes                           */
/* ------------------------------------------------------------------ */

export function recomputeIncludedSetFromReady(
  raw: Raw,
  learned: Set<string>,
): Set<string> | null {
  const readyFields = new Set<string>();

  for (const n of raw.def.nodes) {
    if (learnStateForNode(n, learned) === 'ready') readyFields.add(fieldOfId(n.id));
  }

  if (!readyFields.size) return null;
  // If every field already has a ready definition, there is nothing to focus on.
  if (raw.fields.every((field) => readyFields.has(field))) return null;

  const included = new Set<string>();

  for (const n of raw.def.nodes) {
    if (learnStateForNode(n, learned) === 'learned') included.add(n.id);
    else if (readyFields.has(fieldOfId(n.id))) included.add(n.id);
  }

  return included;
}

/* ------------------------------------------------------------------ */
/*  Select next ready definition                                      */
/* ------------------------------------------------------------------ */

export function selectNextReady(
  raw: Raw,
  rendered: DefGraph,
  learned: Set<string>,
): string | null {
  void raw; // kept for API stability
  // Levels on rendered nodes are the absolute db levels (see renderGraph);
  // do not recompute them here. Full deps are preserved, so readiness is
  // computed against the complete dependency set.
  const ready = rendered.nodes.filter((n) => learnStateForNode(n, learned) === 'ready');
  if (!ready.length) return null;

  ready.sort((a, b) => {
    const la = a.level ?? 0;
    const lb = b.level ?? 0;
    if (la !== lb) return la - lb;
    return a.id.localeCompare(b.id);
  });

  return ready[0].id;
}

/* ------------------------------------------------------------------ */
/*  Field groups (definitions grouped by field)                        */
/* ------------------------------------------------------------------ */

export function buildFieldGroups(
  raw: Raw,
  rendered: DefGraph,
  learned: Set<string>,
): { groups: FieldGroup[]; visibleNodeIds: Set<string> } {
  const visibleNodeIds = computeVisibleSet(rendered, learned);
  const renderedById = new Map(rendered.nodes.map((n) => [n.id, n] as const));

  const definitionsByField = new Map<string, DefNode[]>(raw.fields.map((field) => [field, []]));

  for (const leaf of raw.def.nodes) {
    const field = fieldOfId(leaf.id);
    const group = definitionsByField.get(field);
    if (!group) continue;

    const rawLeaf = raw.byId.get(leaf.id) ?? leaf;
    // Prefer the dynamically computed level from the rendered graph.
    group.push({ ...rawLeaf, level: renderedById.get(leaf.id)?.level ?? rawLeaf.level ?? 0 });
  }

  const stateOf = (leaf: DefNode): LearnState => {
    const base = learnStateForNode(leaf, learned);
    return base === 'not-ready' && visibleNodeIds.has(leaf.id) ? 'pre-ready' : base;
  };

  const groups: FieldGroup[] = raw.fields.map((field) => ({
    field,
    definitions: (definitionsByField.get(field) ?? []).sort((a, b) => {
      const ra = learnStateRank(stateOf(a));
      const rb = learnStateRank(stateOf(b));
      if (ra !== rb) return ra - rb;
      const da = a.absLevel ?? a.level ?? 0;
      const db = b.absLevel ?? b.level ?? 0;
      if (da !== db) return da - db;
      return (a.title ?? a.id).localeCompare(b.title ?? b.id);
    }),
  }));

  return { groups, visibleNodeIds };
}

/* ------------------------------------------------------------------ */
/*  Radial layout                                                      */
/* ------------------------------------------------------------------ */

export type RadialLayout = {
  firstLevel: number;
  cx: number;
  cy: number;
  ringGap: number;
  base: number;
  maxLevel: number;
  halfWidths: number[];
  pos: Map<string, Pos>;
};

export const NODE_LABEL_OFFSET = 20;
// Leave room for two 32-unit outlines, including their strokes, plus a small gap.
const MIN_NODE_SPACING = 72;

export function radialLayout(graph: DefGraph, width: number, height: number, firstLevel = 0): RadialLayout {
  const cx = width / 2;
  const cy = height / 2;
  const maxLevel = Math.max(0, ...graph.nodes.map((n) => n.level ?? 0));
  const maxLabel = Math.max(6, ...graph.nodes.map((n) => n.title?.length ?? 0));
  const ringGap = Math.max(54, Math.min(120, 30 + maxLabel * 2.4));
  const byLevel = d3.group(graph.nodes, (n: DefNode) => n.level ?? 0);
  const placed = new Map<string, Pos>();
  const halfWidths: number[] = [];
  let base = firstLevel > 0 ? 84 : 56;

  // Adjacent centers on a regular n-gon are 2r sin(pi/n) apart.
  for (const [level, nodes] of byLevel) {
    if (nodes.length < 2) continue;
    const minRadius = MIN_NODE_SPACING / (2 * Math.sin(Math.PI / nodes.length));
    base = Math.max(base, minRadius - (level - firstLevel) * ringGap);
  }

  const levelOffset = (level: number) =>
    (hash01(String(level)) * 0.9 + level * 0.37) % (Math.PI * 2);

  for (let level = firstLevel; level <= maxLevel; level++) {
    const nodes = (byLevel.get(level) ?? []).sort((a, b) => a.id.localeCompare(b.id));
    const count = nodes.length;
    if (!count) continue;

    const r = base + (level - firstLevel) * ringGap;
    const step = (2 * Math.PI) / count;
    const offset = level === 0 ? -Math.PI / 2 + (count % 2 === 0 ? step / 2 : 0) : levelOffset(level);
    halfWidths[level] = r;

    for (let i = 0; i < count; i++) {
      const angle = offset + i * step;
      const dx = r * Math.cos(angle);
      placed.set(nodes[i].id, { x: cx + dx, y: cy + r * Math.sin(angle) });
      halfWidths[level] = Math.max(halfWidths[level], Math.abs(dx) + NODE_LABEL_OFFSET + textWidthPx(nodes[i].title));
    }
  }

  return { cx, cy, ringGap, base, firstLevel, maxLevel, halfWidths, pos: placed };
}

/* ------------------------------------------------------------------ */
/*  Progress ring                                                      */
/* ------------------------------------------------------------------ */

export type LevelProgress = {
  /** Learned definitions of the level, hidden ones included. */
  count: number;
  /** Learned plus ready definitions; blocked ones are left out. */
  total: number;
  /** The ready definitions of the level, by id. */
  remaining: DefNode[];
};

/**
 * Progress of one track level. Excluded prerequisites can leave other
 * definitions of the level blocked, so only ready ones are left to learn.
 */
export function levelProgress(track: DefGraph, level: number, learned: Set<string>): LevelProgress {
  const nodes = track.nodes.filter((node) => node.level === level);
  const count = nodes.filter((node) => learned.has(node.id)).length;
  const remaining = nodes
    .filter((node) => learnStateForNode(node, learned) === 'ready')
    .sort((a, b) => a.id.localeCompare(b.id));
  return { count, total: count + remaining.length, remaining };
}

/** Length of ring kept clear on each side of a node: its outline plus a gap. */
export const RING_SEGMENT_GAP = 19;

export type RingSegment = {
  id: string;
  /** Two arcs of the ring, to the left and to the right of the node. */
  d: string;
};

const TAU = Math.PI * 2;

/** Arc of radius `r` from angle `from` over `sweep` radians, in pieces of at most a half circle. */
function arcPath(center: Pos, r: number, from: number, sweep: number): string {
  const pieces = Math.max(1, Math.ceil(sweep / Math.PI - 1e-9));
  const step = sweep / pieces;
  const point = (angle: number) =>
    `${(center.x + r * Math.cos(angle)).toFixed(2)},${(center.y + r * Math.sin(angle)).toFixed(2)}`;
  const radius = +r.toFixed(2);
  let d = `M${point(from)}`;
  for (let i = 1; i <= pieces; i++) d += `A${radius},${radius} 0 0 1 ${point(from + step * i)}`;
  return d;
}

/**
 * The ring of `nodes` as a progress ring: every node colors the ring from
 * halfway to its previous neighbour to halfway to its next one (in angular
 * order around `center`), with a clear stretch of `gap` on each side of the
 * node itself. Together the segments cover the whole ring.
 */
export function ringSegments(
  nodes: DefNode[],
  pos: Map<string, Pos>,
  center: Pos,
  r: number,
  gap = RING_SEGMENT_GAP,
): RingSegment[] {
  const placed = nodes
    .map((node) => {
      const p = pos.get(node.id);
      return p ? { node, angle: Math.atan2(p.y - center.y, p.x - center.x) } : null;
    })
    .filter((placed): placed is { node: DefNode; angle: number } => placed !== null)
    .sort((a, b) => a.angle - b.angle);
  const count = placed.length;
  if (!count) return [];

  // Angular distance from a node to its next neighbour; a lone node owns the whole ring.
  const distance = (from: number, to: number) => (to - from + TAU) % TAU || TAU;

  return placed.map(({ node, angle }, i) => {
    const before = distance(placed[(i - 1 + count) % count].angle, angle) / 2;
    const after = distance(angle, placed[(i + 1) % count].angle) / 2;
    // Never more than the arc it bounds, so that each side keeps some length.
    const clear = Math.min(gap / r, before / 2, after / 2);
    return {
      id: node.id,
      d: `${arcPath(center, r, angle - before, before - clear)} ${arcPath(center, r, angle + clear, after - clear)}`,
    };
  });
}

/* ------------------------------------------------------------------ */
/*  Progress stats computation                                         */
/* ------------------------------------------------------------------ */

export function computeStats(
  rendered: DefGraph,
  learned: Set<string>,
): {
  totalDefs: number;
  learnedDefs: number;
  totalEdges: number;
  unlockedEdges: number;
  totalLevels: number;
  completedLevels: number;
} {
  const totalDefs = rendered.nodes.length;
  const learnedDefs = rendered.nodes.reduce((acc, n) => acc + (learned.has(n.id) ? 1 : 0), 0);

  const totalEdges = rendered.edges.length;
  const unlockedEdges = rendered.edges.reduce((acc, e) => acc + (learned.has(e.target) ? 1 : 0), 0);

  const totalCountByLevel = new Map<number, number>();
  const learnedCountByLevel = new Map<number, number>();

  for (const n of rendered.nodes) {
    const lvl = n.level ?? 0;
    totalCountByLevel.set(lvl, (totalCountByLevel.get(lvl) ?? 0) + 1);
    if (learned.has(n.id)) {
      learnedCountByLevel.set(lvl, (learnedCountByLevel.get(lvl) ?? 0) + 1);
    }
  }

  // Levels are absolute (db-wide), so a narrowed track can skip levels.
  // Count only the levels that actually contain definitions.
  let completedLevels = 0;
  let totalLevels = 0;
  for (const [lvl, total] of totalCountByLevel) {
    if (!total) continue;
    totalLevels++;
    if ((learnedCountByLevel.get(lvl) ?? 0) === total) completedLevels++;
  }

  return {
    totalDefs,
    learnedDefs,
    totalEdges,
    unlockedEdges,
    totalLevels,
    completedLevels,
  };
}

export function computeGroupStats(raw: Raw, learned: Set<string>) {
  const groups = raw.def.groups ?? [];
  const learnedGroups = groups.filter(({ definitions }) => {
    const ids = referencesClosure(raw, definitions);
    return ids.size > 0 && [...ids].every((id) => learned.has(id));
  }).length;
  return { learnedGroups, totalGroups: groups.length };
}

/** Learning states in the order they fill the progress bar, from the left. */
const PROGRESS_BAR_STATES: LearnState[] = ['learned', 'ready', 'pre-ready', 'not-ready'];

export type StateShare = {
  state: LearnState;
  count: number;
  /** Count relative to all definitions in the graph (0 for an empty graph). */
  fraction: number;
};

/**
 * Share of definitions per learning state, in progress-bar order. States are
 * the ones the graph draws the nodes in (`effectiveState`), so the bar always
 * matches the node colors.
 */
export function computeStateShares(graph: DefGraph | null, learned: Set<string>): StateShare[] {
  const counts: Record<LearnState, number> = { learned: 0, ready: 0, 'pre-ready': 0, 'not-ready': 0 };
  if (graph) {
    const visibleSet = computeVisibleSet(graph, learned);
    for (const n of graph.nodes) counts[effectiveState(n, learned, visibleSet)]++;
  }

  const total = graph?.nodes.length ?? 0;
  return PROGRESS_BAR_STATES.map((state) => ({
    state,
    count: counts[state],
    fraction: total ? counts[state] / total : 0,
  }));
}

/* ------------------------------------------------------------------ */
/*  Markdown content helpers                                           */
/* ------------------------------------------------------------------ */

export function escapeHtml(s: string): string {
  return s
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#39;');
}

export function normalizeMdForViewer(md: string): string {
  const lines = md.replace(/\r\n?/g, '\n').split('\n');
  const out: string[] = [];

  let i = 0;
  while (i < lines.length && !lines[i].trim()) i++;
  if (i < lines.length && /^#{1,2}\s+/.test(lines[i].trim())) i++;

  for (; i < lines.length; i++) out.push(lines[i]);

  while (out.length && !out[0].trim()) out.shift();
  while (out.length && !out[out.length - 1].trim()) out.pop();

  const collapsed: string[] = [];
  let blank = 0;
  for (const l of out) {
    if (!l.trim()) {
      blank++;
      if (blank <= 2) collapsed.push('');
      continue;
    }
    blank = 0;
    collapsed.push(l);
  }

  return collapsed.join('\n');
}

export function renderMdToHtml(
  md: string,
  deps: string[],
  renderedNodes: DefNode[],
): string {
  const clean = normalizeMdForViewer(md);
  const byId = new Map(renderedNodes.map((n) => [n.id, n] as const));
  const depMap = new Map<string, { id: string; title: string }>();
  const normalizedDeps = new Map<string, string[]>();

  const addNormalizedCandidate = (key: string, id: string) => {
    const arr = normalizedDeps.get(key) ?? [];
    if (!arr.includes(id)) arr.push(id);
    normalizedDeps.set(key, arr);
  };

  for (const id of deps) {
    const node = byId.get(id);
    const t = node?.title ?? id.split('/').at(-1) ?? id;
    depMap.set(id, { id, title: t });

    const field = id.split('/')[0];
    const idSuffix = id.split('/').at(-1);
    if (field && idSuffix) addNormalizedCandidate(`${field}/${normalizeId(idSuffix)}`, id);
  }

  const linkRe = /\[([^\]]+)\]\(([^)]+)\)/g;

  const replaced = clean.replace(linkRe, (_m, labelRaw, hrefRaw) => {
    const label = String(labelRaw ?? '').trim();
    const href = String(hrefRaw ?? '').trim();

    let depId: string | undefined;
    if (depMap.has(href)) depId = href;

    if (!depId) {
      const normalizedHref = href.includes('/')
        ? `${href.split('/')[0]}/${normalizeId(href.split('/').at(-1) ?? '')}`
        : normalizeId(href);
      const normalizedMatches = normalizedDeps.get(normalizedHref) ?? [];
      if (normalizedMatches.length === 1) depId = normalizedMatches[0];
    }

    if (!depId && href.includes('/')) {
      const suffix = '/' + href.split('/').filter(Boolean).pop();
      const field = href.split('/')[0];
      const candidates = Array.from(depMap.keys()).filter(
        (id) => id.startsWith(field + '/') && id.endsWith(suffix),
      );
      if (candidates.length === 1) depId = candidates[0];
    }

    if (!depId) return escapeHtml(label || href);

    const dep = depMap.get(depId)!;
    return `<span class="dep" data-dep="${escapeHtml(dep.id)}">${escapeHtml(label || dep.title)}</span>`;
  });

  const paragraphs = replaced
    .split(/\n\s*\n+/g)
    .map((p) => p.replace(/\s*\n\s*/g, ' ').trim())
    .filter(Boolean);

  return paragraphs.map((p) => `<p>${p}</p>`).join('');
}

/* ------------------------------------------------------------------ */
/*  Search filtering helpers                                           */
/* ------------------------------------------------------------------ */;

/** Case/diacritics-insensitive search key for a definition's title and aliases. */
function normalizedSearchKeys(n: DefNode): string[] {
  const keys = [normalizeId(n.title ?? ''), normalizeId(n.id)];
  for (const alias of n.aliases ?? []) {
    const k = normalizeId(alias);
    if (k && !keys.includes(k)) keys.push(k);
  }
  return keys.filter(Boolean);
}

export function nodeMatchesQuery(n: DefNode, query: string): boolean {
  const q = normalizeId(query);
  if (!q) return false;
  return normalizedSearchKeys(n).some((key) => key.includes(q));
}

/** "title (alias1, alias2)" for search result rows, or just the title. */
export function nodeSearchLabel(n: DefNode): string {
  if (n.aliases?.length) return `${n.title} (${n.aliases.join(', ')})`;
  return n.title;
}

function walkGraph(raw: Raw, startIds: Iterable<string>): Set<string> {
  const out = new Set<string>();
  const stack: string[] = [];

  // Build adjacency
  const nextById = new Map<string, string[]>();
  for (const n of raw.def.nodes) nextById.set(n.id, []);

  for (const n of raw.def.nodes) {
    nextById.set(n.id, (n.deps ?? []).filter((d) => raw.byId.has(d)));
  }

  for (const id of startIds) stack.push(id);

  while (stack.length) {
    const id = stack.pop()!;
    if (out.has(id)) continue;
    if (!raw.byId.has(id)) continue;
    out.add(id);
    for (const nxt of nextById.get(id) ?? []) stack.push(nxt);
  }

  return out;
}

/* ------------------------------------------------------------------ */
/*  Track filtering                                                    */
/* ------------------------------------------------------------------ */

/** All prerequisites needed before `id` can be learned (including `id` itself). */
export function prerequisiteClosure(raw: Raw, id: string): Set<string> {
  return walkGraph(raw, [id]);
}

/**
 * All definitions referenced (transitively) by any id in `startIds`,
 * including the starting ids themselves. These are the lower-level,
 * more basic definitions that should be learned first.
 */
export function referencesClosure(raw: Raw, startIds: Iterable<string>): Set<string> {
  return walkGraph(raw, startIds);
}

export type TrackFilters = {
  /** Include all definitions referenced by the selected ones. */
  includeReferences: boolean;
  /** Ids of groups whose definitions form the track. */
  groupIds: string[];
  /** Extra individual definition ids added to the track. */
  definitionIds: string[];
};

/**
 * Compute the set of definition ids that belong to the current learning track:
 * the union of the selected groups' definitions plus the explicitly selected
 * definitions, optionally expanded with everything they (transitively)
 * reference — the basic definitions one should learn first. Definitions
 * outside the track are NOT pulled in; `renderGraph` recomputes levels so
 * such gaps do not break the layout.
 */
export function computeTrackSet(raw: Raw, filters: TrackFilters): Set<string> {
  const selected = new Set<string>();

  const groupsById = new Map((raw.def.groups ?? []).map((g) => [g.id, g] as const));
  for (const groupId of filters.groupIds) {
    const group = groupsById.get(groupId);
    if (!group) continue;
    for (const id of group.definitions) selected.add(id);
  }

  for (const id of filters.definitionIds) {
    if (raw.byId.has(id)) selected.add(id);
  }

  if (!filters.includeReferences || selected.size === 0) return selected;

  return referencesClosure(raw, selected);
}

/** True when `filters` equals the given default track filters. */
export function isDefaultTrackFilters(filters: TrackFilters, defaults: TrackFilters): boolean {
  return (
    filters.includeReferences === defaults.includeReferences &&
    setEquals(filters.groupIds, defaults.groupIds) &&
    setEquals(filters.definitionIds, defaults.definitionIds)
  );
}

function setEquals(a: Iterable<string>, b: Iterable<string>): boolean {
  const sa = a instanceof Set ? (a as Set<string>) : new Set(a);
  const sb = b instanceof Set ? (b as Set<string>) : new Set(b);
  if (sa.size !== sb.size) return false;
  for (const x of sa) if (!sb.has(x)) return false;
  return true;
}

/** Intersection helper that handles nulls. */
export function intersectSets(a: Set<string>, b: Set<string>): Set<string> {
  const out = new Set<string>();
  for (const x of a) if (b.has(x)) out.add(x);
  return out;
}

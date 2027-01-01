import { useReducer, useCallback, useEffect, useMemo, useRef } from 'react';
import { useLocation, useNavigationType, useSearchParams } from 'react-router-dom';
import defs from '../../../docs/defs.json';
import type { DefGraph, DefNode, Raw, LearnState } from '../types';
import type { BottomTab } from '../types';
import {
  buildRaw,
  computeTrackSet,
  renderGraph,
  selectNextReady,
  nodeMatchesQuery,
} from '../lib/graph';
import {
  DEFAULT_FILTERS,
  DEFAULT_TRACK_FILTERS,
  DEFAULT_VISUALIZATION_FILTERS,
  cloneFilters,
  trackEquals,
  sanitizePersistedFilters,
  type PersistedFilters,
  type TrackFilters,
  type VisualizationFilters,
} from '../lib/filters';
import {
  filtersFromSearchParams,
  filtersToSearchParams,
  selectedIdFromSearchParams,
  withSelectedDefinition,
} from '../lib/urlParams';
import {
  loadLearnedFromStorage,
  saveLearnedToStorage,
  clearLearnedFromStorage,
  loadFiltersFromStorage,
  saveFiltersToStorage,
  clearFiltersFromStorage,
  loadPanelCollapsed,
  savePanelCollapsed,
} from '../lib/storage';

/* ------------------------------------------------------------------ */
/*  Reducer state shape                                               */
/* ------------------------------------------------------------------ */

type ReducerState = {
  // Graph data
  raw: Raw | null;
  learned: Set<string>;
  selectedLeafId: string | null;
  // Bottom panel state
  panelCollapsed: boolean;
  activeTab: BottomTab;
  // Search
  searchQuery: string;
  // Filters (persisted)
  filters: PersistedFilters;
  // Modal states
  infoOpen: boolean;
  resetConfirmOpen: boolean;
};

function initialReducerState(): ReducerState {
  return {
    raw: null,
    learned: loadLearnedFromStorage(),
    selectedLeafId: null,
    panelCollapsed: loadPanelCollapsed(),
    activeTab: 'definition',
    searchQuery: '',
    filters: cloneFilters(DEFAULT_FILTERS),
    infoOpen: false,
    resetConfirmOpen: false,
  };
}

/* ------------------------------------------------------------------ */
/*  Action types                                                       */
/* ------------------------------------------------------------------ */

const enum A {
  DATA_LOADED = 'DATA_LOADED',
  INIT_COMPLETE = 'INIT_COMPLETE',
  MARK_LEARNED = 'MARK_LEARNED',
  MARK_UNLEARNED = 'MARK_UNLEARNED',
  AUTO_SELECT_NEXT = 'AUTO_SELECT_NEXT',
  RESET_PROGRESS = 'RESET_PROGRESS',
  SELECT_LEAF = 'SELECT_LEAF',
  URL_SELECT = 'URL_SELECT',
  CLEAR_SELECTION = 'CLEAR_SELECTION',
  SET_PANEL_COLLAPSED = 'SET_PANEL_COLLAPSED',
  SET_ACTIVE_TAB = 'SET_ACTIVE_TAB',
  SET_SEARCH_QUERY = 'SET_SEARCH_QUERY',
  SET_TRACK_FILTERS = 'SET_TRACK_FILTERS',
  SET_VISUALIZATION_FILTERS = 'SET_VISUALIZATION_FILTERS',
  RESET_FILTERS = 'RESET_FILTERS',
  SET_INFO_OPEN = 'SET_INFO_OPEN',
  SET_RESET_CONFIRM_OPEN = 'SET_RESET_CONFIRM_OPEN',
  FOCUS_MODE = 'FOCUS_MODE',
}

/* ------------------------------------------------------------------ */
/*  Actions                                                            */
/* ------------------------------------------------------------------ */

type Action =
  | { type: A.DATA_LOADED; raw: Raw; filters: PersistedFilters }
  | { type: A.INIT_COMPLETE; selectedLeafId: string | null; showInfo: boolean }
  | { type: A.MARK_LEARNED; id: string }
  | { type: A.MARK_UNLEARNED; id: string }
  | { type: A.AUTO_SELECT_NEXT; selectedLeafId: string | null }
  | { type: A.RESET_PROGRESS }
  | { type: A.SELECT_LEAF; id: string }
  | { type: A.URL_SELECT; id: string | null }
  | { type: A.CLEAR_SELECTION }
  | { type: A.SET_PANEL_COLLAPSED; collapsed: boolean }
  | { type: A.SET_ACTIVE_TAB; tab: BottomTab }
  | { type: A.SET_SEARCH_QUERY; query: string }
  | { type: A.SET_TRACK_FILTERS; track: TrackFilters }
  | { type: A.SET_VISUALIZATION_FILTERS; visualization: VisualizationFilters }
  | { type: A.RESET_FILTERS }
  | { type: A.SET_INFO_OPEN; open: boolean }
  | { type: A.SET_RESET_CONFIRM_OPEN; open: boolean }
  | { type: A.FOCUS_MODE; selectedLeafId: string | null };

/* ------------------------------------------------------------------ */
/*  Reducer                                                            */
/* ------------------------------------------------------------------ */

function reducer(state: ReducerState, action: Action): ReducerState {
  switch (action.type) {
    case A.DATA_LOADED:
      // Filters were resolved by the caller (URL params take precedence over
      // persisted storage) and are already sanitized against known ids.
      return { ...state, raw: action.raw, filters: action.filters };

    case A.INIT_COMPLETE:
      return {
        ...state,
        selectedLeafId: action.selectedLeafId,
        infoOpen: action.showInfo || state.infoOpen,
        activeTab: action.selectedLeafId ? 'definition' : state.activeTab,
        panelCollapsed: state.panelCollapsed,
      };

    case A.MARK_LEARNED: {
      const next = new Set(state.learned);
      next.add(action.id);
      saveLearnedToStorage(next);
      return { ...state, learned: next };
    }

    case A.MARK_UNLEARNED: {
      const next = new Set(state.learned);
      next.delete(action.id);
      saveLearnedToStorage(next);
      return { ...state, learned: next };
    }

    case A.AUTO_SELECT_NEXT:
      return {
        ...state,
        selectedLeafId: action.selectedLeafId,
        activeTab: action.selectedLeafId ? 'definition' : state.activeTab,
      };

    case A.RESET_PROGRESS:
      clearLearnedFromStorage();
      saveLearnedToStorage(new Set());
      clearFiltersFromStorage();
      return {
        ...state,
        learned: new Set(),
        filters: cloneFilters(DEFAULT_FILTERS),
        selectedLeafId: null,
        resetConfirmOpen: false,
      };
    case A.SELECT_LEAF:
      savePanelCollapsed(false);
      return {
        ...state,
        selectedLeafId: action.id,
        activeTab: 'definition',
        panelCollapsed: false,
      };

    case A.URL_SELECT:
      // Selection driven by the URL (browser back/forward, deep link):
      // behave exactly like clicking the definition, except that the URL is
      // not written back (it is already the source of truth here).
      if (action.id === null) {
        return { ...state, selectedLeafId: null };
      }
      savePanelCollapsed(false);
      return {
        ...state,
        selectedLeafId: action.id,
        activeTab: 'definition',
        panelCollapsed: false,
      };

    case A.CLEAR_SELECTION:
      return { ...state, selectedLeafId: null };

    case A.SET_PANEL_COLLAPSED:
      savePanelCollapsed(action.collapsed);
      return { ...state, panelCollapsed: action.collapsed };

    case A.SET_ACTIVE_TAB:
      return { ...state, activeTab: action.tab };

    case A.SET_SEARCH_QUERY:
      return { ...state, searchQuery: action.query };

    case A.SET_TRACK_FILTERS: {
      const filters: PersistedFilters = {
        track: action.track,
        visualization: state.filters.visualization,
      };
      saveFiltersToStorage(filters);
      return { ...state, filters };
    }

    case A.SET_VISUALIZATION_FILTERS: {
      const filters: PersistedFilters = {
        track: state.filters.track,
        visualization: action.visualization,
      };
      saveFiltersToStorage(filters);
      return { ...state, filters };
    }

    case A.RESET_FILTERS: {
      // Storage is cleared (not overwritten): on the next load, absent
      // storage falls back to the default filters.
      clearFiltersFromStorage();
      return { ...state, filters: cloneFilters(DEFAULT_FILTERS), searchQuery: '' };
    }

    case A.SET_INFO_OPEN:
      return { ...state, infoOpen: action.open };

    case A.SET_RESET_CONFIRM_OPEN:
      return { ...state, resetConfirmOpen: action.open };

    case A.FOCUS_MODE:
      return {
        ...state,
        selectedLeafId: action.selectedLeafId,
        // Do not change activeTab / panelCollapsed; focus must not affect panel visibility
      };

    default:
      return state;
  }
}

/* ------------------------------------------------------------------ */
/*  Public types                                                       */
/* ------------------------------------------------------------------ */

export type AppState = {
  raw: Raw | null;
  rendered: DefGraph | null;
  /** Graph restricted to the current track (before visualization filters). */
  trackGraph: DefGraph | null;
  learned: Set<string>;
  selectedLeafId: string | null;
  selectedNode: DefNode | null;
  panelCollapsed: boolean;
  activeTab: BottomTab;
  searchQuery: string;
  searchMatches: DefNode[];
  filters: PersistedFilters;
  filtersAreDefault: boolean;
  infoOpen: boolean;
  resetConfirmOpen: boolean;
};

export type AppActions = {
  markLearned: (id: string) => void;
  markUnlearned: (id: string) => void;
  resetProgress: () => void;
  selectLeaf: (id: string) => void;
  clearSelection: () => void;
  setPanelCollapsed: (collapsed: boolean) => void;
  setActiveTab: (tab: BottomTab) => void;
  setSearchQuery: (q: string) => void;
  setTrackFilters: (track: TrackFilters) => void;
  setVisualizationFilters: (visualization: VisualizationFilters) => void;
  resetFilters: () => void;
  setInfoOpen: (open: boolean) => void;
  setResetConfirmOpen: (open: boolean) => void;
  focusMode: () => void;
  overviewMode: () => void;
  nextReadyId: string | null;
};

/* ------------------------------------------------------------------ */
/*  Hook                                                              */
/* ------------------------------------------------------------------ */

export function useAppState(): AppState & AppActions {
  const [state, dispatch] = useReducer(reducer, undefined, initialReducerState);
  const [searchParams, setSearchParams] = useSearchParams();

  // ── Load bundled data on mount ───────────────────────────────────
  useEffect(() => {
    const raw = buildRaw(defs as DefGraph);

    // Resolve the initial filters: URL params win (shared-link support) and
    // are persisted so the user returns to the same view later; otherwise
    // fall back to persisted storage, and finally to the defaults.
    const groupIds = new Set((raw.def.groups ?? []).map((g) => g.id));
    const nodeIds = new Set(raw.def.nodes.map((n) => n.id));
    const { filters: urlFilters, present } = filtersFromSearchParams(searchParams);

    let filters: PersistedFilters;
    if (present) {
      filters = sanitizePersistedFilters(urlFilters, groupIds, nodeIds);
    } else {
      filters = loadFiltersFromStorage(groupIds, nodeIds);
    }

    // Definition deep link (`sel=...`): a shared link to a specific
    // definition. Filters are NOT taken from the URL in that case (only
    // `sel` present), so the recipient's persisted view is kept.
    const urlSelectedId = selectedIdFromSearchParams(searchParams);
    const initialSelectedLeafId =
      urlSelectedId && raw.byId.has(urlSelectedId) ? urlSelectedId : null;

    // Persist the resolved view and keep the URL in sync with it, so the
    // address bar always reflects the active (non-default) filters and the
    // link is shareable. The `sel` param is preserved (valid deep link) so
    // reloading keeps showing the same definition.
    saveFiltersToStorage(filters);
    setSearchParams(
      withSelectedDefinition(filtersToSearchParams(filters), initialSelectedLeafId),
      { replace: true },
    );

    dispatch({ type: A.DATA_LOADED, raw, filters });
    // Initial resolution must run only once; searchParams is read on mount.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // ── Derive search matches for dropdown (id/title/aliases) ────────
  const searchMatches = useMemo<DefNode[]>(() => {
    if (!state.raw) return [];
    if (!state.searchQuery.trim()) return [];

    const matches = state.raw.def.nodes.filter((n) => nodeMatchesQuery(n, state.searchQuery));
    matches.sort((a, b) => a.id.localeCompare(b.id));
    return matches.slice(0, 80);
  }, [state.raw, state.searchQuery]);

  // ── Track graph: groups + definitions (+ references) ────────────
  const trackGraph = useMemo<DefGraph | null>(() => {
    if (!state.raw) return null;
    const trackSet = computeTrackSet(state.raw, state.filters.track);
    if (trackSet.size === 0) return { nodes: [], edges: [] };
    return renderGraph(state.raw, trackSet);
  }, [state.raw, state.filters.track]);

  // ── Final rendered graph: visualization filters on top of track ──
  const rendered = useMemo<DefGraph | null>(() => {
    if (!state.raw || !trackGraph) return null;
    if (trackGraph.nodes.length === 0) return trackGraph;

    const learned = state.learned;
    const v = state.filters.visualization;

    const byId = new Map(trackGraph.nodes.map((n) => [n.id, n] as const));
    const preReadySet = new Set<string>();
    for (const e of trackGraph.edges) {
      if (!learned.has(e.target)) continue;
      const dep = byId.get(e.source);
      if (!dep || learned.has(dep.id)) continue;
      const deps = dep.deps ?? [];
      if (!deps.every((d) => learned.has(d))) preReadySet.add(dep.id);
    }

    const stateOf = (n: DefNode): LearnState => {
      if (learned.has(n.id)) return 'learned';
      const deps = n.deps ?? [];
      if (deps.every((d) => learned.has(d))) return 'ready';
      return preReadySet.has(n.id) ? 'pre-ready' : 'not-ready';
    };

    const keep = trackGraph.nodes.filter((n) => {
      const st = stateOf(n);
      if (st === 'learned') return v.showLearned;
      if (st === 'ready') return v.showReady;
      if (st === 'pre-ready') return v.showPreReady;
      return v.showNotReady;
    });

    if (keep.length === trackGraph.nodes.length) return trackGraph;
    return renderGraph(state.raw, new Set(keep.map((n) => n.id)));
  }, [trackGraph, state.learned, state.filters.visualization, state.raw]);

  const nextReadyId = useMemo(
    () => state.raw && rendered ? selectNextReady(state.raw, rendered, state.learned) : null,
    [state.raw, rendered, state.learned],
  );

  // ── Derive selected node ─────────────────────────────────────────
  const selectedNode = useMemo<DefNode | null>(() => {
    if (!state.selectedLeafId || !state.raw) return null;
    // Look up in the full database so the definition content stays available
    // even when the node is filtered out of the current visualization.
    return state.raw.byId.get(state.selectedLeafId) ?? null;
  }, [state.raw, state.selectedLeafId]);

  // ── One-time initialization after data + graph are ready ─────────
  const initDone = useRef(false);
  useEffect(() => {
    if (!state.raw || !rendered || initDone.current) return;
    initDone.current = true;

    // A valid `sel` deep link overrides the "next ready" auto-selection.
    const urlSelectedId = selectedIdFromSearchParams(searchParams);
    const deepLinkId =
      urlSelectedId && state.raw.byId.has(urlSelectedId) ? urlSelectedId : null;

    const nextId = deepLinkId ?? nextReadyId;

    dispatch({
      type: A.INIT_COMPLETE,
      selectedLeafId: nextId,
      showInfo: state.learned.size === 0,
    });
    // Keep the URL pointing at the initial definition (replace, no history
    // entry) so the invariant "selected definition ⟺ sel param" holds from
    // the start and back/forward behaves consistently. Params are rebuilt
    // from the reducer state: the functional form of setSearchParams can
    // observe a stale snapshot during these init commits.
    setSearchParams(
      withSelectedDefinition(filtersToSearchParams(state.filters), nextId),
      { replace: true },
    );
    // Runs once; searchParams is read at init time only.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [state.raw, rendered]);

  // ── Reconcile selection with the URL (browser back/forward) ──────
  // App-driven selections write `sel` to the URL themselves, so a mismatch
  // means the URL changed externally: the user pressed browser back/forward
  // (POP) between visited definitions. Apply the URL's selection then.
  // Loop-safe: dispatching URL_SELECT re-syncs the state without writing to
  // the URL, so the effect settles immediately.
  const location = useLocation();
  const navigationType = useNavigationType();
  useEffect(() => {
    if (!initDone.current) return; // not hydrated yet
    if (navigationType !== 'POP') return; // app-driven (PUSH/REPLACE)

    const urlSelectedId = selectedIdFromSearchParams(searchParams);
    const validId = urlSelectedId && state.raw?.byId.has(urlSelectedId) ? urlSelectedId : null;
    if (validId !== state.selectedLeafId) {
      dispatch({ type: A.URL_SELECT, id: validId });
    }
    // state.selectedLeafId is read for comparison only.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [location, searchParams]);

  // ── Auto-select next ready after marking learned ─────────────────────
  const pendingMarkId = useRef<string | null>(null);
  useEffect(() => {
    if (!pendingMarkId.current || !state.raw || !rendered) return;

    // Confirm the mark was applied (the id is now in the learned set)
    if (!state.learned.has(pendingMarkId.current)) return;
    pendingMarkId.current = null;

    // Select next ready within the CURRENTLY FILTERED graph
    dispatch({ type: A.AUTO_SELECT_NEXT, selectedLeafId: nextReadyId });
    // App-driven jump (not a user navigation): keep the URL in sync without
    // adding a history entry. Params are rebuilt from reducer state to avoid
    // stale snapshots (see the init effect above).
    setSearchParams(
      withSelectedDefinition(filtersToSearchParams(state.filters), nextReadyId),
      { replace: true },
    );
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [state.raw, rendered, state.learned, nextReadyId]);

  // ── Filters are at their default values? ─────────────────────────
  const filtersAreDefault = useMemo(
    () =>
      trackEquals(state.filters.track, DEFAULT_TRACK_FILTERS) &&
      JSON.stringify(state.filters.visualization) === JSON.stringify(DEFAULT_VISUALIZATION_FILTERS),
    [state.filters],
  );

  // ── Action creators ──────────────────────────────────────────────

  const markLearned = useCallback((id: string) => {
    pendingMarkId.current = id;
    dispatch({ type: A.MARK_LEARNED, id });
  }, []);

  const markUnlearned = useCallback((id: string) => {
    pendingMarkId.current = null;
    dispatch({ type: A.MARK_UNLEARNED, id });
  }, []);

  const resetProgress = useCallback(() => {
    dispatch({ type: A.RESET_PROGRESS });
    // Resetting progress also restores default filters and clears the
    // selection → clean the URL (no `sel`, no filter params).
    setSearchParams(
      withSelectedDefinition(filtersToSearchParams(cloneFilters(DEFAULT_FILTERS)), null),
      { replace: true },
    );
  }, [setSearchParams]);

  const selectLeaf = useCallback(
    (id: string) => {
      dispatch({ type: A.SELECT_LEAF, id });
      // Re-clicking the already-selected definition must not pile up
      // identical history entries (back would appear to do nothing).
      if (id === state.selectedLeafId) return;
      // Route to the definition: push a history entry so browser back/forward
      // navigates between visited definitions. Filters are preserved.
      setSearchParams(
        withSelectedDefinition(filtersToSearchParams(state.filters), id),
        { replace: false },
      );
    },
    [setSearchParams, state.selectedLeafId, state.filters],
  );

  const clearSelection = useCallback(() => {
    dispatch({ type: A.CLEAR_SELECTION });
    setSearchParams(
      withSelectedDefinition(filtersToSearchParams(state.filters), null),
      { replace: true },
    );
  }, [setSearchParams, state.filters]);

  const setPanelCollapsed = useCallback((collapsed: boolean) => {
    dispatch({ type: A.SET_PANEL_COLLAPSED, collapsed });
  }, []);

  const setActiveTab = useCallback((tab: BottomTab) => {
    dispatch({ type: A.SET_ACTIVE_TAB, tab });
  }, []);

  const setSearchQuery = useCallback((query: string) => {
    dispatch({ type: A.SET_SEARCH_QUERY, query });
  }, []);

  const setTrackFilters = useCallback(
    (track: TrackFilters) => {
      const filters: PersistedFilters = {
        track,
        visualization: state.filters.visualization,
      };
      dispatch({ type: A.SET_TRACK_FILTERS, track });
      // Filter changes never add history entries; the current selection
      // (`sel`) is kept so the URL keeps pointing at the open definition.
      setSearchParams(
        withSelectedDefinition(filtersToSearchParams(filters), state.selectedLeafId),
        { replace: true },
      );
    },
    [state.filters.visualization, state.selectedLeafId, setSearchParams],
  );

  const setVisualizationFilters = useCallback(
    (visualization: VisualizationFilters) => {
      const filters: PersistedFilters = {
        track: state.filters.track,
        visualization,
      };
      dispatch({ type: A.SET_VISUALIZATION_FILTERS, visualization });
      // Filter changes never add history entries; `sel` is kept (see above).
      setSearchParams(
        withSelectedDefinition(filtersToSearchParams(filters), state.selectedLeafId),
        { replace: true },
      );
    },
    [state.filters.track, state.selectedLeafId, setSearchParams],
  );

  const resetFilters = useCallback(() => {
    dispatch({ type: A.RESET_FILTERS });
    setSearchParams(
      withSelectedDefinition(
        filtersToSearchParams(cloneFilters(DEFAULT_FILTERS)),
        state.selectedLeafId,
      ),
      { replace: true },
    );
  }, [setSearchParams, state.selectedLeafId]);

  const setInfoOpen = useCallback((open: boolean) => {
    dispatch({ type: A.SET_INFO_OPEN, open });
  }, []);

  const setResetConfirmOpen = useCallback((open: boolean) => {
    dispatch({ type: A.SET_RESET_CONFIRM_OPEN, open });
  }, []);

  const focusMode = useCallback(() => {
    if (!nextReadyId) return;
    dispatch({ type: A.FOCUS_MODE, selectedLeafId: nextReadyId });
    // App-driven jump (not a user navigation): replace, no history entry.
    setSearchParams(
      withSelectedDefinition(filtersToSearchParams(state.filters), nextReadyId),
      { replace: true },
    );
  }, [nextReadyId, state.filters, setSearchParams]);

  const overviewMode = useCallback(() => {
    // GraphCanvas handles zoom; no state change needed
  }, []);

  return {
    raw: state.raw,
    rendered,
    trackGraph,
    learned: state.learned,
    selectedLeafId: state.selectedLeafId,
    selectedNode,
    panelCollapsed: state.panelCollapsed,
    activeTab: state.activeTab,
    searchQuery: state.searchQuery,
    searchMatches,
    filters: state.filters,
    filtersAreDefault,
    infoOpen: state.infoOpen,
    resetConfirmOpen: state.resetConfirmOpen,
    markLearned,
    markUnlearned,
    resetProgress,
    selectLeaf,
    clearSelection,
    setPanelCollapsed,
    setActiveTab,
    setSearchQuery,
    setTrackFilters,
    setVisualizationFilters,
    resetFilters,
    setInfoOpen,
    setResetConfirmOpen,
    focusMode,
    overviewMode,
    nextReadyId,
  };
}

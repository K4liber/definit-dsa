import {
    DEFAULT_FILTERS,
    cloneFilters,
    isLevelCount,
    type PersistedFilters,
} from './filters';

/**
 * URL query-string encoding of the filter state and the selected definition.
 *
 * Only values that differ from the defaults are written, so a default view
 * has a clean URL and shared links stay short. An absent parameter always
 * means "use the default value".
 *
 * The selected definition (`sel`) is not a filter: it is the routing target.
 * It is written on every definition navigation (pushing a history entry) so
 * browser back/forward moves between definitions.
 */

/** Query-string keys; short but readable since they are user-visible. */
export const URL_KEYS = {
    includeReferences: 'ref',
    groups: 'groups',
    definitions: 'defs',
    recentLevels: 'levels',
    showLearned: 'learned',
    showReady: 'ready',
    showPreReady: 'preready',
    showNotReady: 'notready',
    selectedDefinition: 'sel',
} as const;

/**
 * Keys that count as "filter params present" for the URL-over-storage
 * precedence on load. `sel` is excluded on purpose: a shared definition
 * deep link must not discard the recipient's persisted filters.
 */
const FILTER_URL_KEYS = Object.values(URL_KEYS).filter(
    (key) => key !== URL_KEYS.selectedDefinition,
);

/** Serialize filters into query params, omitting values equal to defaults. */
export function filtersToSearchParams(filters: PersistedFilters): URLSearchParams {
    const params = new URLSearchParams();
    const defaults = DEFAULT_FILTERS;

    if (filters.track.includeReferences !== defaults.track.includeReferences) {
        params.set(URL_KEYS.includeReferences, encodeBool(filters.track.includeReferences));
    }

    if (!idListsEqual(filters.track.groupIds, defaults.track.groupIds)) {
        params.set(URL_KEYS.groups, filters.track.groupIds.join(','));
    }

    if (!idListsEqual(filters.track.definitionIds, defaults.track.definitionIds)) {
        params.set(URL_KEYS.definitions, filters.track.definitionIds.join(','));
    }

    if (filters.visualization.recentLevels !== defaults.visualization.recentLevels) {
        params.set(URL_KEYS.recentLevels, String(filters.visualization.recentLevels));
    }
    if (filters.visualization.showLearned !== defaults.visualization.showLearned) {
        params.set(URL_KEYS.showLearned, encodeBool(filters.visualization.showLearned));
    }
    if (filters.visualization.showReady !== defaults.visualization.showReady) {
        params.set(URL_KEYS.showReady, encodeBool(filters.visualization.showReady));
    }
    if (filters.visualization.showPreReady !== defaults.visualization.showPreReady) {
        params.set(URL_KEYS.showPreReady, encodeBool(filters.visualization.showPreReady));
    }
    if (filters.visualization.showNotReady !== defaults.visualization.showNotReady) {
        params.set(URL_KEYS.showNotReady, encodeBool(filters.visualization.showNotReady));
    }

    return params;
}

/**
 * Parse filters from query params; absent or invalid values fall back to the
 * defaults. `present` tells whether the URL contained any filter parameter at
 * all (used to decide URL-over-storage precedence on load).
 */
export function filtersFromSearchParams(params: URLSearchParams): {
    filters: PersistedFilters;
    present: boolean;
} {
    const out = cloneFilters(DEFAULT_FILTERS);

    const includeReferences = decodeBool(params.get(URL_KEYS.includeReferences));
    if (includeReferences !== undefined) out.track.includeReferences = includeReferences;

    const groupIds = decodeIds(params.get(URL_KEYS.groups));
    if (groupIds !== undefined) out.track.groupIds = groupIds;

    const definitionIds = decodeIds(params.get(URL_KEYS.definitions));
    if (definitionIds !== undefined) out.track.definitionIds = definitionIds;

    const levels = params.get(URL_KEYS.recentLevels);
    if (levels !== null && /^\d*$/.test(levels) && isLevelCount(Number(levels))) {
        out.visualization.recentLevels = Number(levels);
    }

    const showLearned = decodeBool(params.get(URL_KEYS.showLearned));
    if (showLearned !== undefined) out.visualization.showLearned = showLearned;

    const showReady = decodeBool(params.get(URL_KEYS.showReady));
    if (showReady !== undefined) out.visualization.showReady = showReady;

    const showPreReady = decodeBool(params.get(URL_KEYS.showPreReady));
    if (showPreReady !== undefined) out.visualization.showPreReady = showPreReady;

    const showNotReady = decodeBool(params.get(URL_KEYS.showNotReady));
    if (showNotReady !== undefined) out.visualization.showNotReady = showNotReady;

    const present = FILTER_URL_KEYS.some((key) => params.has(key));
    return { filters: out, present };
}

/* ------------------------------------------------------------------ */
/*  Selected definition (routing)                                     */
/* ------------------------------------------------------------------ */

/** Read the selected definition id from query params; absent/empty → null. */
export function selectedIdFromSearchParams(params: URLSearchParams): string | null {
    const raw = params.get(URL_KEYS.selectedDefinition);
    return raw && raw.trim().length > 0 ? raw.trim() : null;
}

/**
 * Copy `params` with the selected definition id set (or removed when null).
 * Other params (filters) are preserved untouched.
 */
export function withSelectedDefinition(
    params: URLSearchParams,
    id: string | null,
): URLSearchParams {
    const next = new URLSearchParams(params);
    if (id === null) {
        next.delete(URL_KEYS.selectedDefinition);
    } else {
        next.set(URL_KEYS.selectedDefinition, id);
    }
    return next;
}

function encodeBool(v: boolean): string {
    return v ? '1' : '0';
}

/** '1'/'true' → true, '0'/'false' → false, absent/invalid → undefined. */
function decodeBool(raw: string | null): boolean | undefined {
    if (raw === null) return undefined;
    const v = raw.trim().toLowerCase();
    if (v === '1' || v === 'true') return true;
    if (v === '0' || v === 'false') return false;
    return undefined;
}

/** Comma-separated ids → deduplicated list; absent → undefined; empty → []. */
function decodeIds(raw: string | null): string[] | undefined {
    if (raw === null) return undefined;
    const ids = raw
        .split(',')
        .map((s) => s.trim())
        .filter((s) => s.length > 0);
    return Array.from(new Set(ids));
}

/** Order-insensitive list equality. */
function idListsEqual(a: string[], b: string[]): boolean {
    if (a.length !== b.length) return false;
    const sb = new Set(b);
    return a.every((x) => sb.has(x));
}

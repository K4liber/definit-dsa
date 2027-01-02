import React, { useMemo, useState, useEffect, useRef, useCallback } from 'react';
import type { Raw, DefNode } from '../types';
import { computeTrackSet, nodeSearchLabel, referencesClosure } from '../lib/graph';
import { isLevelCount, type TrackFilters, type VisualizationFilters } from '../lib/filters';

function DefinitionSummary({ node }: { node: DefNode }) {
  const field = node.id.split('/')[0] || node.id;
  const level = node.absLevel ?? node.level ?? 0;

  return (
    <span className="definitionSummary" data-definition-id={node.id} title={nodeSearchLabel(node)}>
      <span className="definitionName">{node.title}</span>
      <span className="definitionMeta">
        <span className="definitionField">{field}</span>
        <span aria-hidden="true">·</span>
        <span className="definitionLevel">L{level}</span>
      </span>
    </span>
  );
}

type Props = {
  // Track filtering
  raw: Raw;
  trackFilters: TrackFilters;
  onSetTrackFilters: (track: TrackFilters) => void;

  // Visualization filtering
  visualizationFilters: VisualizationFilters;
  onSetVisualizationFilters: (visualization: VisualizationFilters) => void;

  // Filtering results: nodes currently visible on the graph
  visibleNodes: DefNode[];

  // Reset
  onResetFilters: () => void;

  // Search (definition multi-select within the track)
  searchQuery: string;
  matches: DefNode[];
  onSearchChange: (q: string) => void;

  // Filtering results: select a visible definition (same as clicking its node)
  onSelectDefinition: (id: string) => void;
};

const FiltersTab: React.FC<Props> = ({
  raw,
  trackFilters,
  onSetTrackFilters,
  visualizationFilters,
  onSetVisualizationFilters,
  visibleNodes,
  onResetFilters,
  searchQuery,
  matches,
  onSearchChange,
  onSelectDefinition,
}) => {
  // ── Groups ────────────────────────────────────────────────────────
  const groups = useMemo(
    () => (raw.def.groups ?? [])
      .map(({ id, name, definitions }) => ({
        id,
        name,
        count: trackFilters.includeReferences
          ? referencesClosure(raw, definitions).size
          : definitions.length,
      }))
      .sort((a, b) => a.name.localeCompare(b.name)),
    [raw, trackFilters.includeReferences],
  );

  const selectedGroupIds = useMemo(() => new Set(trackFilters.groupIds), [trackFilters.groupIds]);

  const toggleGroup = useCallback(
    (groupId: string, checked: boolean) => {
      const next = new Set(trackFilters.groupIds);
      if (checked) next.add(groupId);
      else next.delete(groupId);
      onSetTrackFilters({ ...trackFilters, groupIds: Array.from(next).sort() });
    },
    [trackFilters, onSetTrackFilters],
  );

  // ── Definitions multi-select ──────────────────────────────────────
  const selectedDefinitionIds = useMemo(
    () => new Set(trackFilters.definitionIds),
    [trackFilters.definitionIds],
  );

  const toggleDefinition = useCallback(
    (id: string, checked: boolean) => {
      const next = new Set(trackFilters.definitionIds);
      if (checked) next.add(id);
      else next.delete(id);
      onSetTrackFilters({ ...trackFilters, definitionIds: Array.from(next).sort() });
    },
    [trackFilters, onSetTrackFilters],
  );

  // ── Search dropdown (search by id, title and aliases) ─────────────
  const [searchOpen, setSearchOpen] = useState(false);
  const [levelsCleared, setLevelsCleared] = useState(false);
  const searchBoxRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!searchOpen) return;
    const onDocClick = (ev: MouseEvent) => {
      if (searchBoxRef.current && !searchBoxRef.current.contains(ev.target as Node)) {
        setSearchOpen(false);
      }
    };
    document.addEventListener('mousedown', onDocClick);
    return () => document.removeEventListener('mousedown', onDocClick);
  }, [searchOpen]);

  const trackSize = useMemo(() => computeTrackSet(raw, trackFilters).size, [raw, trackFilters]);

  const setRecentLevels = useCallback(
    (recentLevels: number, cleared = false) => {
      if (!isLevelCount(recentLevels)) return;
      setLevelsCleared(cleared);
      onSetVisualizationFilters({ ...visualizationFilters, recentLevels });
    },
    [onSetVisualizationFilters, visualizationFilters],
  );

  return (
    <div className="panelSection filtersTab">
      <h3>Filters</h3>

      <div className="filtersLayout">
        {/* ── Track filtering ─────────────────────────────────────── */}
        <section className="filterSection" aria-label="Track filtering">
          <h4 className="filterSectionTitle">
            Track ({trackSize} definitions selected)
          </h4>

          <label className="filterCheck">
            <input
              type="checkbox"
              aria-label="Include prerequisites"
              checked={trackFilters.includeReferences}
              onChange={(e) =>
                onSetTrackFilters({ ...trackFilters, includeReferences: e.target.checked })
              }
            />
            Include prerequisites
          </label>

          <h5 className="filterSubheading">Groups</h5>
          <div className="filterOptions filterGroups">
            {groups.map((group) => (
              <label key={group.id} className="filterCheck">
                <input
                  type="checkbox"
                  aria-label={`Group ${group.name}`}
                  checked={selectedGroupIds.has(group.id)}
                  onChange={(e) => toggleGroup(group.id, e.target.checked)}
                />
                {group.name} ({group.count})
              </label>
            ))}
          </div>

          <h5 className="filterSubheading">Definitions</h5>
          <div className="searchBox" ref={searchBoxRef} role="combobox" aria-expanded={searchOpen}>
            <input
              type="text"
              aria-label="Search definition"
              placeholder="Search name, id or alias"
              autoComplete="off"
              enterKeyHint="search"
              value={searchQuery}
              onChange={(e) => {
                onSearchChange(e.target.value);
                setSearchOpen(true);
              }}
              onFocus={() => {
                if (matches.length) setSearchOpen(true);
              }}
            />

            {searchOpen && matches.length > 0 && (
              <div className="searchMatches" role="listbox" aria-label="Definition matches">
                {matches.map((m) => {
                  const checked = selectedDefinitionIds.has(m.id);
                  return (
                    <label key={m.id} className="searchMatch">
                      <input
                        type="checkbox"
                        checked={checked}
                        onChange={(ev) => {
                          toggleDefinition(m.id, ev.target.checked);
                        }}
                      />
                      <DefinitionSummary node={m} />
                    </label>
                  );
                })}
              </div>
            )}
          </div>

          {trackFilters.definitionIds.length > 0 && (
            <div className="selectedDefinitions" role="list" aria-label="Selected definitions">
              {trackFilters.definitionIds.map((id) => {
                const node = raw.byId.get(id);
                const label = node?.title ?? id;
                return (
                  <span key={id} className="selectedDefinitionChip" role="listitem" title={node ? nodeSearchLabel(node) : id}>
                    <span className="selectedDefinitionLabel">{label}</span>
                    <button
                      type="button"
                      className="chipRemove"
                      aria-label={`Remove ${id} from track`}
                      onClick={() => toggleDefinition(id, false)}
                    >
                      ×
                    </button>
                  </span>
                );
              })}
            </div>
          )}
        </section>

        {/* ── Visualization filtering ──────────────────────────────── */}
        <section className="filterSection" aria-label="Visualization filtering">
          <h4 className="filterSectionTitle">Visualization</h4>

          <p className="filterNote">These settings only change the graph, not your track or progress.</p>

          <div className="recentLevelsControl">
            <label className="recentLevelsLabel" htmlFor="recent-levels">
              Recent levels to keep
            </label>
            <div className="recentLevelsStepper">
              <button
                type="button"
                className="levelStepperButton"
                aria-label="Decrease recent levels"
                disabled={visualizationFilters.recentLevels === 0}
                onClick={() => setRecentLevels(visualizationFilters.recentLevels - 1)}
              >
                −
              </button>
              <input
                id="recent-levels"
                type="number"
                min="0"
                step="1"
                inputMode="numeric"
                aria-label="Recent levels to keep"
                aria-describedby="recentLevelsHint"
                value={levelsCleared && visualizationFilters.recentLevels === 0 ? '' : visualizationFilters.recentLevels}
                onChange={(e) => {
                  const { value, validity } = e.currentTarget;
                  if (!validity.valid) return;
                  setRecentLevels(Number(value), value === '');
                }}
              />
              <button
                type="button"
                className="levelStepperButton"
                aria-label="Increase recent levels"
                onClick={() => setRecentLevels(visualizationFilters.recentLevels + 1)}
              >
                +
              </button>
            </div>
          </div>
          <p className="filterNote" id="recentLevelsHint">
            Count back from the Focus level, including it. The green center shows how many
            definitions are grouped from earlier, completed levels. Enter 0 or clear the
            field to group all completed levels.
          </p>

          <div className="filterOptions visualizationOptions">
            <label className="filterCheck">
              <input
                type="checkbox"
                aria-label="Show learned definitions"
                checked={visualizationFilters.showLearned}
                onChange={(e) =>
                  onSetVisualizationFilters({ ...visualizationFilters, showLearned: e.target.checked })
                }
              />
              Show learned definitions
            </label>
            <label className="filterCheck">
              <input
                type="checkbox"
                aria-label="Show ready-to-learn definitions"
                checked={visualizationFilters.showReady}
                onChange={(e) =>
                  onSetVisualizationFilters({ ...visualizationFilters, showReady: e.target.checked })
                }
              />
              Show ready-to-learn definitions
            </label>
            <label className="filterCheck">
              <input
                type="checkbox"
                aria-label="Show pre-ready definitions"
                checked={visualizationFilters.showPreReady}
                onChange={(e) =>
                  onSetVisualizationFilters({
                    ...visualizationFilters,
                    showPreReady: e.target.checked,
                  })
                }
              />
              Show pre-ready definitions
            </label>
            <label className="filterCheck">
              <input
                type="checkbox"
                aria-label="Show not-ready definitions"
                checked={visualizationFilters.showNotReady}
                onChange={(e) =>
                  onSetVisualizationFilters({
                    ...visualizationFilters,
                    showNotReady: e.target.checked,
                  })
                }
              />
              Show not-ready definitions
            </label>
          </div>
        </section>
        {/* ── Filtering results ────────────────────────────────────── */}
        <section className="filterSection" aria-label="Filtering results">
          <h4 className="filterSectionTitle">
            Filtering results ({visibleNodes.length} definitions on the graph)
          </h4>

          {visibleNodes.length === 0 ? (
            <p className="filterNote">No definitions match the current filters.</p>
          ) : (
            <ul className="filterResults" role="list">
              {visibleNodes.map((n) => (
                <li key={n.id}>
                  <button
                    type="button"
                    className="filterResultItem"
                    aria-label={`Select ${n.id} on the graph`}
                    onClick={() => onSelectDefinition(n.id)}
                  >
                    <DefinitionSummary node={n} />
                  </button>
                </li>
              ))}
            </ul>
          )}
        </section>
        {/* ── Reset ────────────────────────────────────────────────── */}
        <div className="filterReset">
          <button type="button" className="btn" aria-label="Reset filters" onClick={onResetFilters}>
            Reset filters
          </button>
        </div>
      </div>
    </div>
  );
};

export default FiltersTab;

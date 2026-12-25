import { useState } from 'react';
import type { DefGraph, Raw } from '../types';
import { computeGroupStats, computeStats } from '../lib/graph';

type Props = {
  raw: Raw;
  /** Track graph (before visualization filters) — stats reflect the whole track. */
  trackGraph: DefGraph;
  learned: Set<string>;
};

const ProgressTab: React.FC<Props> = ({ raw, trackGraph, learned }) => {
  const [scope, setScope] = useState<'filtered' | 'overall'>('filtered');
  const overall = scope === 'overall';
  const stats = computeStats(overall ? raw.def : trackGraph, learned);
  const groups = overall ? computeGroupStats(raw, learned) : null;

  return (
    <div className="panelSection">
      <div className="progressTabs" role="tablist" aria-label="Progress">
        {(['filtered', 'overall'] as const).map((tab) => (
          <button
            key={tab}
            id={`progress-${tab}`}
            type="button"
            role="tab"
            aria-controls="progress-panel"
            aria-selected={scope === tab}
            tabIndex={scope === tab ? 0 : -1}
            onClick={() => setScope(tab)}
            onKeyDown={(event) => {
              if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
              event.preventDefault();
              const next = tab === 'filtered' ? 'overall' : 'filtered';
              setScope(next);
              document.getElementById(`progress-${next}`)?.focus();
            }}
          >
            {tab === 'filtered' ? 'Filtered progress' : 'Overall progress'}
          </button>
        ))}
      </div>
      <div role="tabpanel" id="progress-panel" aria-labelledby={`progress-${scope}`} tabIndex={0}>
        <div className="dagStats">
          <div>{overall ? 'Learned definitions' : 'Definitions learned'}</div>
          <div>{stats.learnedDefs} out of {stats.totalDefs}</div>
          <div>{overall ? 'Unlocked edges' : 'Edges unlocked'}</div>
          <div>{stats.unlockedEdges} out of {stats.totalEdges}</div>
          <div>{overall ? 'Learned levels' : 'Levels completed'}</div>
          <div>{stats.completedLevels} out of {stats.totalLevels}</div>
          {groups && (
            <>
              <div>Learned groups</div>
              <div>{groups.learnedGroups} out of {groups.totalGroups}</div>
            </>
          )}
        </div>
        {overall && (
          <p className="progressNote">A group is learned when all its definitions and prerequisites are learned.</p>
        )}
      </div>
    </div>
  );
};

export default ProgressTab;

import { useMemo } from 'react';
import type { DefGraph } from '../types';
import { COLOR_LEARNED, COLOR_READY } from '../lib/constants';
import { learnStateForNode } from '../lib/graph';

type Props = {
  level: number;
  trackGraph: DefGraph;
  learned: Set<string>;
  selectedId: string | null;
  expanded: boolean;
  onToggle: () => void;
  onSelect: (id: string) => void;
};

const LevelProgress = ({ level, trackGraph, learned, selectedId, expanded, onToggle, onSelect }: Props) => {
  // Count learned nodes even when hidden. Excluded prerequisites can leave
  // other nodes on this ring blocked, so only ready nodes belong in yellow.
  const { count, remaining } = useMemo(() => {
    const nodes = trackGraph.nodes.filter((node) => node.level === level);
    return {
      count: nodes.filter((node) => learned.has(node.id)).length,
      remaining: nodes
        .filter((node) => learnStateForNode(node, learned) === 'ready')
        .sort((a, b) => a.id.localeCompare(b.id)),
    };
  }, [trackGraph, level, learned]);
  const total = count + remaining.length;

  return (
    <>
      <button
        type="button"
        className="levelProgress"
        aria-label={`Level ${level}: ${count} of ${total} learned. Remaining definitions`}
        aria-expanded={expanded}
        aria-controls={expanded ? 'remaining-definitions' : undefined}
        onClick={onToggle}
      >
        <strong>Level {level}</strong>
        <span className="levelBar" aria-hidden="true" style={{ backgroundColor: COLOR_READY }}>
          <span style={{ backgroundColor: COLOR_LEARNED, width: `${(count / total) * 100}%` }} />
        </span>
        <span>{count}/{total}</span>
      </button>
      {expanded && (
        <section id="remaining-definitions" className="bottomPanelContent panelSection" aria-label="Remaining definitions">
          <h3>Remaining definitions</h3>
          <ul className="filterResults">
            {remaining.map((node) => (
              <li key={node.id}>
                <button
                  type="button"
                  className="filterResultItem"
                  aria-current={node.id === selectedId ? 'true' : undefined}
                  onClick={() => onSelect(node.id)}
                >
                  <span className="levelDot" style={{ backgroundColor: COLOR_READY }} />
                  {node.title}
                  {node.id === selectedId && <small>Viewing now</small>}
                </button>
              </li>
            ))}
          </ul>
        </section>
      )}
    </>
  );
};

export default LevelProgress;

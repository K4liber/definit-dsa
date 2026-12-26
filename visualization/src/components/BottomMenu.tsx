import { useMemo, type ReactNode } from 'react';
import type { BottomTab, DefGraph, LearnState } from '../types';
import { computeStateShares, type StateShare } from '../lib/graph';
import ProgressBar from './ProgressBar';

type Props = {
  panelCollapsed: boolean;
  activeTab: BottomTab;
  // Progress bar on the "Progress" button
  trackGraph: DefGraph | null;
  learned: Set<string>;
  onTabClick: (tab: BottomTab) => void;
};

const STATE_LABELS: Record<LearnState, string> = {
  learned: 'Learned',
  ready: 'Ready to learn',
  'pre-ready': 'Pre-ready',
  'not-ready': 'Not ready',
};

/** "Learned 1 (0.3%) · Ready to learn 4 (1.1%) · ..." — tooltip of the progress bar. */
function describeShares(shares: StateShare[]): string {
  const total = shares.reduce((acc, share) => acc + share.count, 0);
  if (!total) return 'No definitions in the track';

  // One decimal: in a track of a few hundred definitions the first learned
  // ones would otherwise all show as "0%".
  return shares
    .map((share) => `${STATE_LABELS[share.state]} ${share.count} (${(share.fraction * 100).toFixed(1)}%)`)
    .join(' · ');
};

const BottomMenu: React.FC<Props> = ({ panelCollapsed, activeTab, trackGraph, learned, onTabClick }) => {
  const shares = useMemo(() => computeStateShares(trackGraph, learned), [trackGraph, learned]);

  const mkBtn = (
    tab: Exclude<BottomTab, null>,
    children: ReactNode,
    extra: { className?: string; title?: string } = {},
  ) => {
    const isActive = activeTab === tab && !panelCollapsed;
    return (
      <button
        key={tab}
        type="button"
        className={`tabBtn ${extra.className ?? ''} ${isActive ? 'active' : ''}`}
        aria-pressed={isActive}
        title={extra.title}
        onClick={() => onTabClick(tab)}
      >
        {children}
      </button>
    );
  };

  return (
    <div className="bottomMenu" role="toolbar" aria-label="Bottom panel tabs">
      {mkBtn('definition', 'Definition')}
      {mkBtn('filters', 'Filters')}
      {mkBtn(
        'progress',
        <>
          <ProgressBar shares={shares} />
          <span className="tabBtnLabel">Progress</span>
        </>,
        { className: 'tabBtnProgress', title: describeShares(shares) },
      )}
    </div>
  );
};

export default BottomMenu;

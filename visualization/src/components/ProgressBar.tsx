import type { StateShare } from '../lib/graph';
import { PROGRESS_BAR_COLORS } from '../lib/constants';

type Props = {
  shares: StateShare[];
};

/**
 * Segmented bar filling the "Progress" button: one segment per learning state
 * (learned on the left), as wide as its share of the definitions. Purely
 * visual — the breakdown is exposed through the button's title.
 */
const ProgressBar: React.FC<Props> = ({ shares }) => (
  <span className="progressBar" aria-hidden="true">
    {shares.map((share) => (
      <span
        key={share.state}
        className={`progressSegment ${share.state}`}
        style={{ flexGrow: share.count, backgroundColor: PROGRESS_BAR_COLORS[share.state] }}
      />
    ))}
  </span>
);

export default ProgressBar;

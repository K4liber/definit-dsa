import type { DefNode } from '../types';
import { COLOR_READY } from '../lib/constants';

type Props = {
  remaining: DefNode[];
  selectedId: string | null;
  onSelect: (id: string) => void;
};

/** Ready definitions of the Focus level, listed when its progress ring is clicked. */
const RemainingDefinitions = ({ remaining, selectedId, onSelect }: Props) => (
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
);

export default RemainingDefinitions;

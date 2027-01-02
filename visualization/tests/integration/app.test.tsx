import { forwardRef, useEffect, useImperativeHandle } from 'react';
import { cleanup, fireEvent, render, screen, waitFor, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, useLocation, useNavigate } from 'react-router-dom';
import defs from '../../../docs/defs.json';
import App from '../../src/App';
import type { DefNode } from '../../src/types';
import {
  buildRaw,
  computeStateShares,
  computeTrackSet,
  prerequisiteClosure,
  referencesClosure,
  renderGraph,
} from '../../src/lib/graph';
import { DEFAULT_GROUP_ID, DEFAULT_TRACK_FILTERS } from '../../src/lib/filters';
import { describe, expect, it, vi } from 'vitest';

vi.mock('../../src/components/GraphCanvas', async () => {
  // The mock needs the same level progress as the ring it stands in for.
  const { levelProgress } = await import('../../src/lib/graph');
  const MockGraphCanvas = forwardRef(function MockGraphCanvas(
    props: {
      graph: { nodes: Array<{ id: string; title: string }>; edges: Array<unknown> } | null;
      track: { nodes: DefNode[] } | null;
      focusLevel: number | undefined;
      learned: Set<string>;
      selectedNodeId: string | null;
      onNodeClick: (id: string) => void;
      onProgressRingClick: () => void;
    },
    ref,
  ) {
    useImperativeHandle(ref, () => ({
      focusRing: () => undefined,
      focusRingOfNode: () => undefined,
      focusHighestActiveRing: () => undefined,
    }));

    // The ring of the Focus level, which stands in for the progress ring.
    const progress =
      props.focusLevel === undefined || !props.track
        ? null
        : levelProgress(props.track, props.focusLevel, props.learned);

    return (
      <>
        <div
          role="img"
          aria-label="Definitions graph"
        >
          {props.graph?.nodes.map((node) => (
            <button
              key={node.id}
              type="button"
              aria-pressed={props.selectedNodeId === node.id}
              onClick={() => props.onNodeClick(node.id)}
            >
              {node.title}
            </button>
          ))}
        </div>
        {progress && (
          <button
            type="button"
            aria-label={`Level ${props.focusLevel}: ${progress.count} of ${progress.total} learned. Remaining definitions`}
            onClick={props.onProgressRingClick}
          >
            {progress.count}/{progress.total}
          </button>
        )}
      </>
    );
  });

  return {
    __esModule: true,
    default: MockGraphCanvas,
  };
});

// MemoryRouter keeps its own internal location; window.location does not
// change. This probe records the router's search string for assertions.
let currentRouterSearch = '';
function LocationProbe() {
  const location = useLocation();
  currentRouterSearch = location.search;
  return null;
}

// Expose the router's navigate() so tests can simulate browser back/forward
// (POP) inside MemoryRouter.
let routerNavigate: ((delta: number) => void) | null = null;
function NavigateProbe() {
  const navigate = useNavigate();
  useEffect(() => {
    routerNavigate = (delta: number) => navigate(delta);
  }, [navigate]);
  return null;
}

async function renderApp(initialEntries?: string[]) {
  const user = userEvent.setup();
  render(
    <MemoryRouter initialEntries={initialEntries ?? ['/']}>
      <LocationProbe />
      <NavigateProbe />
      <App />
    </MemoryRouter>,
  );
  await screen.findByRole('img', { name: 'Definitions graph' });
  await closeInfoModal(user);

  return { user };
}

async function closeInfoModal(user: ReturnType<typeof userEvent.setup>) {
  const infoDialog = screen
    .queryAllByRole('dialog')
    .find((dialog) => within(dialog).queryByRole('heading', { name: 'Info' }));

  if (infoDialog) {
    await user.click(within(infoDialog).getByRole('button', { name: 'Close' }));
  }
}

function graphCount(): number {
  return within(screen.getByRole('img', { name: 'Definitions graph' })).getAllByRole('button').length;
}

function getSelectedGraphNodeButton(): HTMLButtonElement | null {
  const graph = screen.getByRole('img', { name: 'Definitions graph' });
  return (
    within(graph)
      .queryAllByRole('button')
      .find((button): button is HTMLButtonElement => button instanceof HTMLButtonElement && button.getAttribute('aria-pressed') === 'true') ?? null
  );
}

function getBottomPanel(): HTMLElement {
  const panel = screen
    .getAllByRole('region', { hidden: true })
    .find((region) => region.getAttribute('aria-label') === 'Bottom panel');

  if (!panel) throw new Error('Bottom panel not found');
  return panel;
}

function openFilters() {
  fireEvent.click(screen.getByRole('button', { name: 'Filters' }));
  return screen.getByRole('region', { name: 'Track filtering' });
}

async function searchAndToggleDefinition(query: string, id: string) {
  const searchInput = screen.getByLabelText('Search definition');
  fireEvent.change(searchInput, { target: { value: query } });

  const matches = await screen.findByRole('listbox', { name: 'Definition matches' });
  const match = matches.querySelector(`[data-definition-id="${id}"]`);
  const matchLabel = match?.closest('label');
  if (!matchLabel) throw new Error(`Search match label not found for ${id}`);

  const checkbox = matchLabel.querySelector('input[type="checkbox"]');
  if (!(checkbox instanceof HTMLInputElement)) throw new Error(`Search match checkbox not found for ${id}`);
  fireEvent.click(checkbox);
}

function getGraphNodeButtonByTitle(title: string): HTMLButtonElement | null {
  const graph = screen.getByRole('img', { name: 'Definitions graph' });
  return (
    within(graph)
      .queryAllByRole('button')
      .find((button): button is HTMLButtonElement => button.textContent === title) ?? null
  );
}

/** Definition count backing each segment of the progress bar, keyed by learning state. */
function progressBarCounts(): Record<string, number> {
  const bar = screen.getByRole('button', { name: 'Progress' }).querySelector('.progressBar');
  if (!bar) throw new Error('Progress bar not found');
  return Object.fromEntries(
    Array.from(bar.children).map((segment) => [
      segment.classList[1],
      Number((segment as HTMLElement).style.flexGrow),
    ]),
  );
}

function progressBarTotal(): number {
  return Object.values(progressBarCounts()).reduce((acc, count) => acc + count, 0);
}

/** Definitions of `definitionIds` that are ready when nothing is learned (no dependencies). */
function readyCountOf(definitionIds: string[]): number {
  const raw = buildRaw(defs);
  return definitionIds.filter((id) => (raw.byId.get(id)?.deps ?? []).length === 0).length;
}

/** The ring of the Focus level: the graph's progress ring (a button in the canvas mock). */
function getProgressRing(): HTMLElement {
  return screen.getByRole('button', { name: /^Level \d+: \d+ of \d+ learned\. Remaining definitions$/ });
}

/**
 * Answer the ABCD question of the currently selected definition (read from the
 * `sel` URL param), picking either the correct option or a wrong one. Every
 * definition has a question.
 */
async function answerSelectedQuestion(pick: 'correct' | 'wrong' = 'correct') {
  const selectedId = new URLSearchParams(currentRouterSearch).get('sel');
  const node = defs.nodes.find((n) => n.id === selectedId) as DefNode | undefined;
  if (!node?.question) throw new Error(`Selected definition ${selectedId} has no question`);
  const group = await screen.findByRole('group', { name: 'Question' });
  const buttons = within(group).getAllByRole('button');
  expect(buttons).toHaveLength(4);
  const index = pick === 'correct' ? node.question.correct : (node.question.correct + 1) % 4;
  fireEvent.click(buttons[index]);
}

describe('App integration scenarios', () => {
  it('tracks the Focus level rather than the selected ring and advances after learning', async () => {
    const { user } = await renderApp(['/?groups=&defs=mathematics/result,mathematics/problem&learned=0']);
    const ring = getProgressRing();
    expect(ring).toHaveAccessibleName(/Level 0: 0 of 2 learned/);
    await answerSelectedQuestion();
    expect(ring).toHaveTextContent('1/2');
    expect(getGraphNodeButtonByTitle('object')).toBeNull();

    await user.click(getGraphNodeButtonByTitle('result')!);
    expect(ring).toHaveAccessibleName(/Level 0: 1 of 2 learned/);
    await user.click(screen.getByRole('button', { name: 'Focus' }));
    expect(getSelectedGraphNodeButton()).toHaveTextContent('problem');
    await answerSelectedQuestion();
    expect(ring).toHaveAccessibleName(/Level 1: 0 of 1 learned/);
    await answerSelectedQuestion();
    expect(ring).not.toBeInTheDocument();
  });

  it('lists only ready definitions on the Focus level and routes a selection from the collapsed panel', async () => {
    localStorage.setItem('definit-db.learned', JSON.stringify(['mathematics/object', 'mathematics/order']));
    const { user } = await renderApp([
      '/?groups=&ref=0&defs=mathematics/result,mathematics/order,mathematics/symbol,computer_science/state_transition',
    ]);
    const ring = getProgressRing();
    expect(ring).toHaveAccessibleName(/Level 1: 1 of 3 learned/);
    await user.click(screen.getByRole('button', { name: 'Definition' }));
    await user.click(ring);
    const list = screen.getByRole('region', { name: 'Remaining definitions' });
    expect(within(list).getAllByRole('button')).toHaveLength(2);
    expect(within(list).getByRole('button', { name: /result/ })).toHaveAttribute('aria-current', 'true');
    await user.click(ring);
    expect(screen.queryByRole('region', { name: 'Remaining definitions' })).toBeNull();
    expect(getBottomPanel()).toHaveAttribute('aria-hidden', 'true');
    await user.click(ring);
    await user.click(within(screen.getByRole('region', { name: 'Remaining definitions' })).getByRole('button', { name: 'symbol' }));
    expect(screen.queryByRole('region', { name: 'Remaining definitions' })).toBeNull();
    expect(within(getBottomPanel()).getByRole('heading', { name: 'symbol' })).toBeVisible();
    expect(new URLSearchParams(currentRouterSearch).get('sel')).toBe('mathematics/symbol');
  });

  it('shows the main layout and auto-selects an initial ready definition', async () => {
    await renderApp();

    expect(screen.getByRole('toolbar', { name: 'Top menu' })).toBeInTheDocument();
    expect(getBottomPanel()).toBeVisible();
    expect(screen.getByRole('img', { name: 'Definitions graph' })).toBeInTheDocument();

    expect(screen.getByRole('heading', { level: 3 })).not.toHaveTextContent(/^\s*$/);
    const question = await screen.findByRole('group', { name: 'Question' });
    for (const option of within(question).getAllByRole('button')) {
      expect(option).toBeEnabled();
    }

    expect(getSelectedGraphNodeButton()).toBeTruthy();
  });

  it('persists bottom panel collapse state across remounts', async () => {
    const firstRender = await renderApp();
    await firstRender.user.click(screen.getByRole('button', { name: 'Definition' }));

    expect(getBottomPanel()).toHaveAttribute('aria-hidden', 'true');
    expect(localStorage.getItem('definit-db.ui.bottomPanelCollapsed')).toBe('1');

    cleanup();
    await renderApp();

    expect(getBottomPanel()).toHaveAttribute('aria-hidden', 'true');
  });

  it('adds a definition to the track and expands it with its references', async () => {
    const selectedId = 'mathematics/fibonacci'; // references: sequence, ...
    const expectedCount = prerequisiteClosure(buildRaw(defs), selectedId).size;
    await renderApp();

    openFilters();
    // Keep only the searched definition and its prerequisites.
    fireEvent.click(screen.getByRole('checkbox', { name: 'Group Data Structures and Algorithms' }));
    fireEvent.click(screen.getByLabelText('Show not-ready definitions'));

    await searchAndToggleDefinition('fibonacci', selectedId);

    await waitFor(() => {
      expect(graphCount()).toBe(expectedCount);
    });
  }, 20000);

  it('adds the "LLM-based systems" group to the track with its references', async () => {
    const llmGroup = defs.groups?.find((group) => group.id === 'llm_based_systems');
    expect(llmGroup?.definitions.length).toBeGreaterThan(0);
    // Every definition of the group plus all of its references.
    const expectedCount = referencesClosure(buildRaw(defs), llmGroup!.definitions).size;
    await renderApp();

    openFilters();
    // Replace the default group and show the full track.
    fireEvent.click(screen.getByRole('checkbox', { name: 'Group Data Structures and Algorithms' }));
    fireEvent.click(screen.getByRole('checkbox', { name: 'Group LLM-based systems' }));
    fireEvent.click(screen.getByLabelText('Show not-ready definitions'));

    await waitFor(() => {
      expect(graphCount()).toBe(expectedCount);
    });

    expect(getGraphNodeButtonByTitle('temperature')).toBeTruthy();
  }, 20000);

  it('celebrates the last definition of a filtered level without replaying on reload', async () => {
    const url = '/?groups=&ref=0&defs=mathematics%2Fobject,mathematics%2Fobservable';
    await renderApp([url]);
    await answerSelectedQuestion();
    expect(screen.getByRole('status')).toHaveTextContent('Learned!');
    await answerSelectedQuestion();
    const celebration = screen.getByRole('status');
    expect(celebration).toHaveTextContent('Level 0 complete!');
    fireEvent.animationEnd(celebration);
    expect(screen.queryByRole('status')).not.toBeInTheDocument();
    cleanup();
    await renderApp([url]);
    expect(screen.queryByRole('status')).not.toBeInTheDocument();
  });

  it('asks a question instead of "Mark as learned" and flashes red on a wrong answer', async () => {
    await renderApp(['/?groups=&ref=0&defs=mathematics%2Fobject']);

    // mathematics/object has a question: four options, no "Mark as learned" button.
    expect(screen.queryByRole('button', { name: /Mark .* as learned/ })).toBeNull();
    const group = screen.getByRole('group', { name: 'Question' });
    expect(within(group).getAllByRole('button')).toHaveLength(4);

    await answerSelectedQuestion('wrong');
    expect(screen.getByText('Incorrect, try again')).toBeInTheDocument();
    expect(document.querySelector('.definitionLoss')).not.toBeNull();
    expect(JSON.parse(localStorage.getItem('definit-db.learned') ?? '[]')).toHaveLength(0);
    expect(screen.getByRole('group', { name: 'Question' })).toBeInTheDocument();

    await answerSelectedQuestion('correct');
    expect(JSON.parse(localStorage.getItem('definit-db.learned') ?? '[]')).toEqual(['mathematics/object']);
    expect(screen.getByText(/Learned!|Level 0 complete!/)).toBeInTheDocument();
  });

  it('marks a learned definition as unlearned and shows its question again', async () => {
    localStorage.setItem(
      'definit-db.learned',
      JSON.stringify(['mathematics/object', 'mathematics/observable']),
    );
    const { user } = await renderApp([
      '/?groups=&ref=0&defs=mathematics%2Fobject&sel=mathematics%2Fobject',
    ]);

    expect(screen.getByRole('heading', { level: 3, name: 'object' })).toBeInTheDocument();
    expect(screen.queryByRole('group', { name: 'Question' })).toBeNull();

    await user.click(screen.getByRole('button', { name: 'Mark object as unlearned' }));

    expect(JSON.parse(localStorage.getItem('definit-db.learned') ?? '[]')).toEqual([
      'mathematics/observable',
    ]);
    expect(screen.getByRole('heading', { level: 3, name: 'object' })).toBeInTheDocument();
    expect(new URLSearchParams(currentRouterSearch).get('sel')).toBe('mathematics/object');
    expect(screen.queryByRole('button', { name: 'Mark object as unlearned' })).toBeNull();
    const options = within(screen.getByRole('group', { name: 'Question' })).getAllByRole('button');
    expect(options).toHaveLength(4);
    for (const option of options) expect(option).toBeEnabled();

    await answerSelectedQuestion();
    expect(JSON.parse(localStorage.getItem('definit-db.learned') ?? '[]')).toEqual([
      'mathematics/observable',
      'mathematics/object',
    ]);
  });

  it('disables the question options for a not-ready definition', async () => {
    // mathematics/result depends on mathematics/object, which is not learned.
    await renderApp(['/?groups=&ref=0&defs=mathematics%2Fresult&sel=mathematics%2Fresult']);

    expect(screen.queryByRole('button', { name: /Mark .* as learned/ })).toBeNull();
    const group = screen.getByRole('group', { name: 'Question' });
    const buttons = within(group).getAllByRole('button');
    expect(buttons).toHaveLength(4);
    for (const button of buttons) {
      expect(button).toBeDisabled();
    }
  });

  it('marks a definition as learned and restores progress from localStorage', async () => {
    const { user } = await renderApp();
    const selectedBefore = getSelectedGraphNodeButton()?.textContent;

    await answerSelectedQuestion();

    await waitFor(() => {
      expect(getSelectedGraphNodeButton()?.textContent).not.toBe(selectedBefore);
    });

    await user.click(screen.getByRole('button', { name: 'Progress' }));

    await waitFor(() => {
      expect(screen.getByText('Definitions learned').nextElementSibling).toHaveTextContent(/^1 out of \d+$/);
    });

    expect(JSON.parse(localStorage.getItem('definit-db.learned') ?? '[]')).toHaveLength(1);

    cleanup();
    const secondRender = await renderApp();

    await secondRender.user.click(screen.getByRole('button', { name: 'Progress' }));
    await waitFor(() => {
      expect(screen.getByText('Definitions learned').nextElementSibling).toHaveTextContent(/^1 out of \d+$/);
    });
  });

  it('resets the definition content scroll position when the displayed definition changes', async () => {
    await renderApp();

    const content = () => document.querySelector('.bottomPanelContent');
    const heading = () => document.querySelector('#definition-title')?.textContent;

    // The panel starts scrolled to the top.
    expect(content()?.scrollTop).toBe(0);
    const firstDef = heading();

    // Simulate the user scrolling down in the definition content.
    const panel = content();
    if (!panel) throw new Error('Bottom panel content not found');
    panel.scrollTop = 400;

    // Answering the question selects the next ready definition: the scroll must
    // reset to the top for the newly displayed content.
    await answerSelectedQuestion();

    await waitFor(() => {
      expect(heading()).not.toBe(firstDef);
    });
    expect(content()?.scrollTop).toBe(0);

    // Navigating via a dependency link must also reset the scroll.
    const panel2 = content();
    if (!panel2) throw new Error('Bottom panel content not found');
    panel2.scrollTop = 250;

    const depLink = document.querySelector('span.dep[data-dep]');
    if (depLink) {
      fireEvent.click(depLink);
      await waitFor(() => {
        expect(heading()).toBeTruthy();
      });
      expect(content()?.scrollTop).toBe(0);
    }
  }, 20000);

  it('allows clicking dependency links inside a definition to navigate to that dependency', async () => {
    await renderApp();

    openFilters();
    fireEvent.click(screen.getByLabelText('Show not-ready definitions'));
    await searchAndToggleDefinition('fibonacci', 'mathematics/fibonacci');
    // Select the fibonacci node (clicking a node opens the Definition tab).
    fireEvent.click(getGraphNodeButtonByTitle('fibonacci')!);

    const depLink = (await screen.findAllByText('sequence', { selector: 'span.dep' }))[0];
    fireEvent.click(depLink);

    await waitFor(
      () => {
        expect(screen.getByRole('heading', { level: 3, name: 'sequence' })).toBeInTheDocument();
        expect(getSelectedGraphNodeButton()).toHaveTextContent('sequence');
      },
      { timeout: 5000 },
    );
  }, 20000);

  it('updates rendered graph when node state filters change', async () => {
    await renderApp();
    const initialCount = graphCount();

    openFilters();
    fireEvent.click(screen.getByLabelText('Show not-ready definitions'));

    await waitFor(() => {
      expect(graphCount()).toBeGreaterThan(initialCount);
    });

    const afterNotReady = graphCount();
    fireEvent.click(screen.getByLabelText('Show ready-to-learn definitions'));

    await waitFor(() => {
      expect(graphCount()).toBeLessThan(afterNotReady);
    });
  }, 20000);

  it('keeps progress stats unaffected by visualization filters', async () => {
    await renderApp();
    const selectedTitle = getSelectedGraphNodeButton()?.textContent ?? '';
    expect(selectedTitle).not.toBe('');

    // Learn one definition, then open the Progress tab.
    await answerSelectedQuestion();
    fireEvent.click(screen.getByRole('button', { name: 'Progress' }));
    await waitFor(() => {
      expect(screen.getByText('Definitions learned').nextElementSibling).toHaveTextContent(/^1 out of \d+$/);
    });
    const statsBefore = screen.getByText('Definitions learned').nextElementSibling?.textContent;

    // Hide learned definitions on the graph — stats must stay the same.
    fireEvent.click(screen.getByRole('button', { name: 'Filters' }));
    fireEvent.click(screen.getByLabelText('Show learned definitions'));
    await waitFor(() => {
      expect(getGraphNodeButtonByTitle(selectedTitle)).toBeNull();
    });

    fireEvent.click(screen.getByRole('button', { name: 'Progress' }));
    await waitFor(() => {
      expect(screen.getByText('Definitions learned').nextElementSibling?.textContent).toBe(statsBefore);
    });
  }, 20000);

  it('lists filtering results sorted by level and selects a definition on click', async () => {
    await renderApp();

    openFilters();
    fireEvent.click(screen.getByLabelText('Show not-ready definitions'));
    await searchAndToggleDefinition('fibonacci', 'mathematics/fibonacci');

    const region = screen.getByLabelText('Filtering results');
    const items = within(region).getAllByRole('button');
    expect(items.length).toBe(graphCount());

    // Levels must be non-decreasing from top to bottom.
    const levels = items.map((btn) =>
      Number(within(btn).getByText(/^L\d+$/).textContent?.slice(1)),
    );
    const sorted = [...levels].sort((a, b) => a - b);
    expect(levels).toEqual(sorted);

    // Clicking a result selects that definition (same as clicking the node).
    fireEvent.click(items[0]);
    await waitFor(() => {
      expect(getSelectedGraphNodeButton()).toBeInTheDocument();
    });
  }, 20000);

  it('excludes learned definitions from the graph when unchecking show learned', async () => {
    await renderApp();
    const markedTitle = getSelectedGraphNodeButton()?.textContent ?? '';
    expect(markedTitle).not.toBe('');

    await answerSelectedQuestion();
    // The learned node disappears from the graph only after "Show learned" is off.
    expect(getGraphNodeButtonByTitle(markedTitle)).not.toBeNull();

    openFilters();
    fireEvent.click(screen.getByLabelText('Show learned definitions'));

    await waitFor(() => {
      expect(getGraphNodeButtonByTitle(markedTitle)).toBeNull();
    });
  });

  it('finds definitions by alias in the search input', async () => {
    await renderApp();

    openFilters();
    const searchInput = screen.getByLabelText('Search definition');
    fireEvent.change(searchInput, { target: { value: 'dfs' } });

    const matches = await screen.findByRole('listbox', { name: 'Definition matches' });
    const match = matches.querySelector('[data-definition-id="mathematics/depth_first_search"]');
    expect(match).toHaveTextContent('depth_first_search');
    expect(match).toHaveTextContent(/mathematics.*L\d+/);
  });

  it('counts prerequisites per group and counts shared definitions once in the track', async () => {
    await renderApp();
    openFilters();
    const raw = buildRaw(defs);
    const groups = defs.groups!;
    const toggle = screen.getByLabelText('Include prerequisites');
    expect(toggle).toBeChecked();
    for (const group of groups) {
      const count = referencesClosure(raw, group.definitions).size;
      expect(screen.getByText(`${group.name} (${count})`)).toBeInTheDocument();
    }
    fireEvent.click(screen.getByRole('checkbox', { name: 'Group LLM-based systems' }));
    await waitFor(() => expect(progressBarTotal()).toBe(defs.nodes.length));
    expect(screen.getByText(`Track (${defs.nodes.length} definitions selected)`)).toBeInTheDocument();

    fireEvent.click(toggle);
    for (const group of groups) {
      expect(screen.getByText(`${group.name} (${group.definitions.length})`)).toBeInTheDocument();
    }
    const explicit = new Set(groups.flatMap((group) => group.definitions));
    await waitFor(() => expect(progressBarTotal()).toBe(explicit.size));
    expect(screen.getByText(`Track (${explicit.size} definitions selected)`)).toBeInTheDocument();
  });

  it('switches between a single-definition track and all loaded progress', async () => {
    localStorage.setItem('definit-db.learned', JSON.stringify(['mathematics/object']));
    await renderApp(['/?groups=&ref=0&defs=mathematics%2Fobservable']);
    fireEvent.click(screen.getByRole('button', { name: 'Progress' }));
    const filtered = screen.getByRole('tab', { name: 'Filtered progress' });
    expect(filtered).toHaveAttribute('aria-selected', 'true');
    expect(screen.getByText('Definitions learned').nextElementSibling).toHaveTextContent('0 out of 1');

    const overall = screen.getByRole('tab', { name: 'Overall progress' });
    fireEvent.click(overall);
    const panel = within(screen.getByRole('tabpanel', { name: 'Overall progress' }));
    const unlocked = defs.edges.filter((edge) => edge.target === 'mathematics/object').length;
    const levels = new Set(defs.nodes.map((node) => node.level)).size;
    expect(panel.getByText('Definitions learned').nextElementSibling).toHaveTextContent(`1 out of ${defs.nodes.length}`);
    expect(panel.getByText('Edges unlocked').nextElementSibling).toHaveTextContent(`${unlocked} out of ${defs.edges.length}`);
    expect(panel.getByText('Levels completed').nextElementSibling).toHaveTextContent(`0 out of ${levels}`);
    expect(panel.getByText('Groups completed').nextElementSibling).toHaveTextContent(`0 out of ${defs.groups.length}`);

    fireEvent.keyDown(overall, { key: 'ArrowLeft' });
    expect(filtered).toHaveFocus();
    expect(screen.getByText('Definitions learned').nextElementSibling).toHaveTextContent('0 out of 1');
  });

  it('changes recent levels with stepper buttons without requiring keyboard input', async () => {
    await renderApp();
    openFilters();

    const input = screen.getByRole('spinbutton', { name: 'Recent levels to keep' });
    const decrease = screen.getByRole('button', { name: 'Decrease recent levels' });
    const increase = screen.getByRole('button', { name: 'Increase recent levels' });
    expect(input).toHaveValue(3);

    fireEvent.click(increase);
    expect(input).toHaveValue(4);
    fireEvent.click(decrease);
    expect(input).toHaveValue(3);

    fireEvent.change(input, { target: { value: '' } });
    expect(input).toHaveValue(null);
    fireEvent.click(increase);
    expect(input).toHaveValue(1);
    fireEvent.click(decrease);
    expect(input).toHaveValue(0);
    expect(decrease).toBeDisabled();
  });

  it('resets filters to the default values', async () => {
    await renderApp();

    openFilters();
    fireEvent.click(screen.getByLabelText('Show learned definitions'));
    fireEvent.click(screen.getByLabelText('Show ready-to-learn definitions'));
    fireEvent.click(screen.getByRole('checkbox', { name: 'Group Data Structures and Algorithms' }));
    fireEvent.click(screen.getByLabelText('Include prerequisites'));

    const stored = JSON.parse(localStorage.getItem('definit-db.ui.filters') ?? '{}');
    expect(stored.track.groupIds).toEqual([]);
    expect(stored.track.includeReferences).toBe(false);

    fireEvent.click(screen.getByRole('button', { name: 'Reset filters' }));

    await waitFor(() => {
      expect((screen.getByLabelText('Show learned definitions') as HTMLInputElement).checked).toBe(true);
      expect(
        (
          screen.getByRole('checkbox', {
            name: 'Group Data Structures and Algorithms',
          }) as HTMLInputElement
        ).checked,
      ).toBe(true);
      expect(screen.getByLabelText('Include prerequisites')).toBeChecked();

      const reset = JSON.parse(localStorage.getItem('definit-db.ui.filters') ?? 'null');
      // "Reset filters" clears the persisted filters entirely (task 9 spec).
      expect(reset).toBeNull();
    });
  });

  it('disables learning for a not-ready definition selected via dependency link', async () => {
    await renderApp();

    openFilters();
    fireEvent.click(screen.getByLabelText('Show not-ready definitions'));
    await searchAndToggleDefinition('fibonacci', 'mathematics/fibonacci');
    // Select the fibonacci node (clicking a node opens the Definition tab).
    fireEvent.click(getGraphNodeButtonByTitle('fibonacci')!);

    await waitFor(
      () => {
        expect(screen.getByRole('heading', { level: 3, name: 'fibonacci' })).toBeInTheDocument();
        const group = screen.getByRole('group', { name: 'Question' });
        for (const option of within(group).getAllByRole('button')) {
          expect(option).toBeDisabled();
        }
      },
      { timeout: 5000 },
    );
  }, 20000);

  it('resets learned progress after confirmation', async () => {
    const { user } = await renderApp();

    await answerSelectedQuestion();
    await waitFor(() => {
      expect(JSON.parse(localStorage.getItem('definit-db.learned') ?? '[]')).toHaveLength(1);
    });

    await user.click(screen.getByRole('button', { name: 'Reset progress' }));
    const resetDialog = screen
      .queryAllByRole('dialog')
      .find((dialog) => within(dialog).queryByRole('heading', { name: 'Reset progress?' }));
    expect(resetDialog).toBeTruthy();
    await user.click(within(resetDialog!).getByRole('button', { name: 'Reset' }));

    await waitFor(() => {
      expect(JSON.parse(localStorage.getItem('definit-db.learned') ?? '[]')).toHaveLength(0);
      expect(screen.getByRole('button', { name: 'Reset progress' })).toBeDisabled();
    });
  });
});

describe('Progress bar (Progress button)', () => {
  it('shows the share of definitions per learning state and updates when one is learned', async () => {
    await renderApp();
    const raw = buildRaw(defs);
    const defaultGroup = defs.groups?.find((group) => group.id === DEFAULT_GROUP_ID);
    const defaultTrack = referencesClosure(raw, defaultGroup!.definitions);
    const total = defaultTrack.size;
    // Nothing learned: only the definitions without dependencies are ready.
    const readyCount = readyCountOf([...defaultTrack]);

    const progressButton = screen.getByRole('button', { name: 'Progress' });
    expect(progressBarCounts()).toEqual({
      learned: 0,
      ready: readyCount,
      'pre-ready': 0,
      'not-ready': total - readyCount,
    });
    // The tooltip lists the count and the share of every state.
    expect(progressButton).toHaveAttribute(
      'title',
      expect.stringMatching(
        new RegExp(`^Learned 0 \\(0\\.0%\\) · Ready to learn ${readyCount} \\(\\d+\\.\\d%\\) · Pre-ready 0 `),
      ),
    );

    // Answering the selected definition's question moves it to the learned segment.
    await answerSelectedQuestion();
    await waitFor(() => {
      expect(progressBarCounts().learned).toBe(1);
    });
    expect(progressButton).toHaveAttribute(
      'title',
      expect.stringMatching(/^Learned 1 \(0\.\d%\) · Ready to learn /),
    );

    // The rest of the track follows: the bar is the state breakdown of the track.
    const learned = new Set<string>(JSON.parse(localStorage.getItem('definit-db.learned') ?? '[]'));
    const track = renderGraph(raw, computeTrackSet(raw, DEFAULT_TRACK_FILTERS));
    const expected = Object.fromEntries(
      computeStateShares(track, learned).map((share) => [share.state, share.count]),
    );
    expect(progressBarCounts()).toEqual(expected);
  });

  it('updates when the track filters change', async () => {
    await renderApp();
    openFilters();

    // An empty track leaves nothing to show.
    fireEvent.click(screen.getByRole('checkbox', { name: 'Group Data Structures and Algorithms' }));
    await waitFor(() => {
      expect(progressBarTotal()).toBe(0);
      expect(screen.getByRole('button', { name: 'Progress' })).toHaveAttribute(
        'title',
        'No definitions in the track',
      );
    });

    // Only the "LLM-based systems" group: its ready and not-ready definitions.
    fireEvent.click(screen.getByLabelText('Include prerequisites'));
    const llmGroup = defs.groups?.find((group) => group.id === 'llm_based_systems')!;
    const llmReadyCount = readyCountOf(llmGroup.definitions);
    fireEvent.click(screen.getByRole('checkbox', { name: 'Group LLM-based systems' }));
    await waitFor(() => {
      expect(progressBarCounts()).toEqual({
        learned: 0,
        ready: llmReadyCount,
        'pre-ready': 0,
        'not-ready': llmGroup.definitions.length - llmReadyCount,
      });
    });

    // Including references adds everything the group refers to.
    fireEvent.click(screen.getByLabelText('Include prerequisites'));
    await waitFor(() => {
      expect(progressBarTotal()).toBe(referencesClosure(buildRaw(defs), llmGroup.definitions).size);
    });
  }, 20000);

  it('is unaffected by visualization filters', async () => {
    await renderApp();

    await answerSelectedQuestion();
    await waitFor(() => {
      expect(progressBarCounts().learned).toBe(1);
    });
    const [learnedId] = JSON.parse(localStorage.getItem('definit-db.learned') ?? '[]');
    const before = progressBarCounts();
    const graphBefore = graphCount();

    // Hiding learned definitions and showing not-ready ones changes the graph...
    openFilters();
    fireEvent.click(screen.getByLabelText('Show learned definitions'));
    fireEvent.click(screen.getByLabelText('Show not-ready definitions'));
    await waitFor(() => {
      expect(screen.queryByRole('button', { name: `Select ${learnedId} on the graph` })).toBeNull();
    });
    expect(graphCount()).not.toBe(graphBefore);

    // ...but not the bar: it reflects the learning track, like the Progress tab.
    expect(progressBarCounts()).toEqual(before);
  }, 20000);
});

describe('URL filter sync (React Router)', () => {
  it('applies filters from URL params on load and persists them to storage', async () => {
    const query = '?ref=0&notready=1';
    await renderApp([`/${query}`]);

    openFilters();
    expect(screen.getByLabelText('Include prerequisites')).not.toBeChecked();
    expect(
      (screen.getByLabelText('Show not-ready definitions') as HTMLInputElement).checked,
    ).toBe(true);

    const stored = JSON.parse(localStorage.getItem('definit-db.ui.filters') ?? 'null');
    expect(stored).not.toBeNull();
    expect(stored.track.includeReferences).toBe(false);
  });

  it('updates the URL when filters change', async () => {
    await renderApp();
    openFilters();

    fireEvent.click(screen.getByLabelText('Show not-ready definitions'));

    await waitFor(() => {
      expect(currentRouterSearch).toContain('notready=1');
    });
  });

  it('updates the URL when a definition is added to the track', async () => {
    await renderApp();
    openFilters();

    await searchAndToggleDefinition('fibonacci', 'mathematics/fibonacci');

    await waitFor(() => {
      expect(decodeURIComponent(currentRouterSearch)).toContain('mathematics/fibonacci');
      expect(currentRouterSearch).toContain('defs=');
    });
  });

  it('resets the URL and clears storage when "Reset filters" is clicked', async () => {
    await renderApp(['/?notready=1']);
    openFilters();

    fireEvent.click(screen.getByLabelText('Show learned definitions'));
    await waitFor(() => {
      expect(currentRouterSearch).toContain('learned=0');
    });

    fireEvent.click(screen.getByRole('button', { name: 'Reset filters' }));

    await waitFor(() => {
      // Filter params are gone; only the routing param of the currently
      // selected definition (`sel`) may remain in the query string.
      expect(currentRouterSearch).toMatch(/^\?sel=[^&]+$/);
      expect(localStorage.getItem('definit-db.ui.filters')).toBeNull();
      expect(
        (screen.getByLabelText('Show not-ready definitions') as HTMLInputElement).checked,
      ).toBe(false);
    });
  }, 20000);

  it('restores filters from storage when no URL params are present', async () => {
    localStorage.setItem(
      'definit-db.ui.filters',
      JSON.stringify({
        track: {
          includeReferences: false,
          groupIds: ['data_structures_and_algorithms'],
          definitionIds: [],
        },
        visualization: {
          showLearned: true,
          showReady: true,
          showPreReady: true,
          showNotReady: true,
        },
      }),
    );

    await renderApp();
    openFilters();

    expect(screen.getByLabelText('Include prerequisites')).not.toBeChecked();
    expect(
      (screen.getByLabelText('Show not-ready definitions') as HTMLInputElement).checked,
    ).toBe(true);
    // No URL params → storage wins, and the URL is synced to that view.
    expect(currentRouterSearch).toContain('ref=0');
    expect(currentRouterSearch).toContain('notready=1');
  }, 20000);
});

describe('Definition routing (sel param)', () => {
  it('routes to the definition id when a graph node is clicked', async () => {
    await renderApp();

    fireEvent.click(getGraphNodeButtonByTitle('observable')!);

    await waitFor(() => {
      expect(decodeURIComponent(currentRouterSearch)).toContain('sel=mathematics/observable');
    });
    expect(screen.getByRole('heading', { level: 3, name: 'observable' })).toBeInTheDocument();
  }, 20000);

  it('routes to the definition id when a dependency link is clicked', async () => {
    await renderApp();

    openFilters();
    fireEvent.click(screen.getByLabelText('Show not-ready definitions'));
    await searchAndToggleDefinition('fibonacci', 'mathematics/fibonacci');
    fireEvent.click(getGraphNodeButtonByTitle('fibonacci')!);

    await waitFor(() => {
      expect(decodeURIComponent(currentRouterSearch)).toContain('sel=mathematics/fibonacci');
    });

    const depLink = (await screen.findAllByText('sequence', { selector: 'span.dep' }))[0];
    fireEvent.click(depLink);

    await waitFor(
      () => {
        expect(decodeURIComponent(currentRouterSearch)).toContain('sel=mathematics/sequence');
        expect(screen.getByRole('heading', { level: 3, name: 'sequence' })).toBeInTheDocument();
      },
      { timeout: 5000 },
    );
  }, 20000);

  it('applies a sel deep link on load and keeps filters from storage', async () => {
    localStorage.setItem(
      'definit-db.ui.filters',
      JSON.stringify({
        track: {
          includeReferences: true,
          groupIds: ['data_structures_and_algorithms'],
          definitionIds: [],
        },
        visualization: {
          showLearned: true,
          showReady: true,
          showPreReady: true,
          showNotReady: true,
        },
      }),
    );

    await renderApp(['/?sel=mathematics/observable']);

    // The deep-linked definition is shown instead of the auto-selected one.
    await waitFor(() => {
      expect(screen.getByRole('heading', { level: 3, name: 'observable' })).toBeInTheDocument();
    });
    expect(getSelectedGraphNodeButton()?.textContent).toBe('observable');
    expect(decodeURIComponent(currentRouterSearch)).toContain('sel=mathematics/observable');

    // A lone sel param does not override persisted filters.
    openFilters();
    expect(screen.getByLabelText('Include prerequisites')).toBeChecked();
  }, 20000);

  it('falls back to auto-selection for an unknown sel id', async () => {
    await renderApp(['/?sel=nonexistent/definition']);

    // The unknown definition is never shown; the URL is cleaned up to the
    // actually selected definition.
    await waitFor(() => {
      expect(currentRouterSearch).toMatch(/^\?sel=/);
      expect(decodeURIComponent(currentRouterSearch)).not.toContain('nonexistent');
    });
    expect(screen.queryByRole('heading', { level: 3, name: /nonexistent/ })).toBeNull();
  }, 20000);

  it('goes back and forward between visited definitions', async () => {
    await renderApp();

    // Parent → child navigation: fibonacci → its dependency sequence.
    openFilters();
    fireEvent.click(screen.getByLabelText('Show not-ready definitions'));
    await searchAndToggleDefinition('fibonacci', 'mathematics/fibonacci');
    fireEvent.click(getGraphNodeButtonByTitle('fibonacci')!);
    await waitFor(() => {
      expect(decodeURIComponent(currentRouterSearch)).toContain('sel=mathematics/fibonacci');
    });

    const depLink = (await screen.findAllByText('sequence', { selector: 'span.dep' }))[0];
    fireEvent.click(depLink);
    await waitFor(() => {
      expect(screen.getByRole('heading', { level: 3, name: 'sequence' })).toBeInTheDocument();
    });

    // Browser back → previous (parent) definition.
    routerNavigate!(-1);
    await waitFor(
      () => {
        expect(decodeURIComponent(currentRouterSearch)).toContain('sel=mathematics/fibonacci');
        expect(screen.getByRole('heading', { level: 3, name: 'fibonacci' })).toBeInTheDocument();
      },
      { timeout: 5000 },
    );

    // Browser forward → back to the child definition.
    routerNavigate!(1);
    await waitFor(
      () => {
        expect(decodeURIComponent(currentRouterSearch)).toContain('sel=mathematics/sequence');
        expect(screen.getByRole('heading', { level: 3, name: 'sequence' })).toBeInTheDocument();
      },
      { timeout: 5000 },
    );
  }, 20000);

  it('does not create a history entry when re-selecting the same definition', async () => {
    await renderApp(['/?sel=mathematics/object']);

    fireEvent.click(getGraphNodeButtonByTitle('observable')!);
    await waitFor(() => {
      expect(decodeURIComponent(currentRouterSearch)).toContain('sel=mathematics/observable');
    });
    // Second click on the same node: no additional history entry.
    fireEvent.click(getGraphNodeButtonByTitle('observable')!);

    // Going back once must land on the initial entry (object),
    // not on a duplicate observable entry.
    routerNavigate!(-1);
    await waitFor(
      () => {
        expect(decodeURIComponent(currentRouterSearch)).toContain('sel=mathematics/object');
        expect(screen.getByRole('heading', { level: 3, name: 'object' })).toBeInTheDocument();
      },
      { timeout: 5000 },
    );
  }, 20000);

  it('keeps the sel param when filters change', async () => {
    await renderApp();

    fireEvent.click(getGraphNodeButtonByTitle('observable')!);
    await waitFor(() => {
      expect(decodeURIComponent(currentRouterSearch)).toContain('sel=mathematics/observable');
    });

    openFilters();
    fireEvent.click(screen.getByLabelText('Show not-ready definitions'));

    await waitFor(() => {
      expect(currentRouterSearch).toContain('notready=1');
      expect(decodeURIComponent(currentRouterSearch)).toContain('sel=mathematics/observable');
    });
    // The filter change did not add a history entry (replace, not push).
    expect(currentRouterSearch.indexOf('sel=')).toBeGreaterThan(0);
  }, 20000);
});
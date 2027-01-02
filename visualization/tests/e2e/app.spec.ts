import { expect, test, type Page } from '@playwright/test';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { buildRaw, computeTrackSet, prerequisiteClosure } from '../../src/lib/graph';
import { DEFAULT_TRACK_FILTERS } from '../../src/lib/filters';
import { COLOR_LEARNED, COLOR_READY } from '../../src/lib/constants';
import type { DefGraph } from '../../src/types';

const defsPath = fileURLToPath(new URL('../../../docs/defs.json', import.meta.url));
const defs = JSON.parse(readFileSync(defsPath, 'utf8')) as DefGraph;

async function gotoApp(page: Page): Promise<void> {
  await page.goto('/');
  await expect(page.getByRole('img', { name: 'Definitions graph' })).toBeVisible();
  await page.waitForFunction(() => {
    return document.querySelectorAll('g.node').length > 0;
  });
}

async function closeInfoModalIfVisible(page: Page): Promise<void> {
  // Initialization (INIT_COMPLETE) both decides the info modal and writes the
  // `sel` routing param. Waiting for that signal avoids probing for the modal
  // before the app decided whether to show it (it can appear late on slow
  // machines and would then block every following interaction).
  await page.waitForURL(/([?&])sel=/, { timeout: 15000 }).catch(() => undefined);
  const dialog = page.getByRole('dialog').filter({ has: page.getByRole('heading', { name: 'Info' }) });
  // The modal opens after the app initializes (only when nothing is learned),
  // which can happen slightly after the graph becomes visible — give it a
  // moment to appear before deciding it will not show.
  await dialog.waitFor({ state: 'visible', timeout: 3000 }).catch(() => undefined);
  if (await dialog.isVisible()) {
    await dialog.getByRole('button', { name: 'Close' }).click();
    await dialog.waitFor({ state: 'hidden', timeout: 5000 }).catch(() => undefined);
  }
}

/**
 * Mark the currently selected definition as learned by answering its ABCD
 * question correctly. Every definition has a question.
 */
async function markSelectedLearned(page: Page): Promise<void> {
  const questionGroup = page.getByRole('group', { name: 'Question' });
  // Wait for the auto-select after the previous click to settle: the displayed
  // definition shows its question (a just-learned definition shows none). The
  // `sel` URL param is updated in the same effect, so it is fresh once the
  // question is visible.
  await questionGroup.waitFor();
  const sel = new URL(page.url()).searchParams.get('sel');
  const node = defs.nodes.find((n) => n.id === sel);
  if (!node?.question) throw new Error(`Selected definition ${sel} has no question`);
  await questionGroup.getByRole('button').nth(node.question.correct).click();
}

test('recent levels follow Focus and group only completed levels', async ({ page }) => {
  test.setTimeout(120_000);
  const raw = buildRaw(defs);
  const track = computeTrackSet(raw, DEFAULT_TRACK_FILTERS);
  const countBelow = (level: number) =>
    raw.def.nodes.filter((n) => track.has(n.id) && (n.level ?? 0) < level).length;
  await gotoApp(page);
  await closeInfoModalIfVisible(page);
  // Complete levels 0–9, then leave level 10 partially learned.
  for (let i = 0; i <= countBelow(10); i++) await markSelectedLearned(page);
  const summary = page.locator('g.groupedLevels');
  // The ring of level 10 is the progress ring: one arc pair per definition,
  // green for the learned one and yellow for the ready ones.
  const progressRing = page.locator('circle.ring.progress');
  const segments = page.locator('path.ringSegment');
  const level10 = countBelow(11) - countBelow(10);
  await expect(progressRing).toHaveCount(1);
  await expect(segments).toHaveCount(level10);
  await expect(segments.and(page.locator(`[stroke="${COLOR_LEARNED}"]`))).toHaveCount(1);
  await expect(segments.and(page.locator(`[stroke="${COLOR_READY}"]`))).toHaveCount(level10 - 1);
  await expect(summary.locator('circle')).toHaveAttribute('fill', COLOR_LEARNED);
  await expect(summary.locator('text')).toHaveText(String(countBelow(8)));
  await expect(page.locator('circle.ring')).toHaveCount(3);
  await page.getByRole('button', { name: 'Filters', exact: true }).click();
  const input = page.getByRole('spinbutton', { name: 'Recent levels to keep' });
  await input.fill('5');
  await expect(summary.locator('text')).toHaveText(String(countBelow(6)));
  await expect(page.locator('circle.ring')).toHaveCount(5);
  await input.clear();
  await expect(summary.locator('text')).toHaveText(String(countBelow(10)));
  await expect(page.locator('circle.ring')).toHaveCount(1);
  await expect(page.locator('g.node title')).toHaveCount(countBelow(11) - countBelow(10));
  await expect(page).toHaveURL(/[?&]levels=0/);
  await input.fill('0');
  await expect(summary.locator('text')).toHaveText(String(countBelow(10)));
  await page.getByRole('checkbox', { name: 'Show learned definitions' }).uncheck();
  await expect(summary).toHaveCount(0);
  await page.getByRole('button', { name: 'Reset filters' }).click();
  await expect(input).toHaveValue('3');
  await expect(summary.locator('text')).toHaveText(String(countBelow(8)));
  await expect(progressRing).toHaveCount(1);
});

test('keeps the filters panel stable on a phone while searching', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await gotoApp(page);
  await closeInfoModalIfVisible(page);
  await page.getByRole('button', { name: 'Filters', exact: true }).click();

  const panel = page.locator('.bottomPanel');
  const before = await panel.boundingBox();
  if (!before) throw new Error('Bottom panel has no layout box');

  await page.getByLabel('Search definition').fill('fibonacci');
  await expect(page.getByRole('listbox', { name: 'Definition matches' })).toBeVisible();
  const after = await panel.boundingBox();
  expect(after?.width).toBe(before.width);
  expect(after?.height).toBe(before.height);

  const horizontalOverflow = await page.locator('.bottomPanelContent').evaluate(
    (element) => element.scrollWidth - element.clientWidth,
  );
  expect(horizontalOverflow).toBeLessThanOrEqual(1);
  await expect(page.locator('.searchMatch .definitionName').first()).toBeVisible();
  await expect(page.locator('.searchMatch .definitionMeta').first()).toBeVisible();

  await page.getByRole('button', { name: 'Increase recent levels' }).click();
  await expect(page.getByRole('spinbutton', { name: 'Recent levels to keep' })).toHaveValue('4');
});

test('shows the main layout and auto-selects an initial ready definition', async ({ page }) => {
  await gotoApp(page);
  await page.evaluate(() => localStorage.clear()); // initial clear
  await closeInfoModalIfVisible(page);

  await expect(page.getByRole('toolbar', { name: 'Top menu' })).toBeVisible();
  await expect(page.getByRole('img', { name: 'Definitions graph' })).toBeVisible();
  await expect(page.locator('.bottomPanel[aria-label="Bottom panel"]')).toBeVisible();
  await expect(page.getByRole('toolbar', { name: 'Bottom panel tabs' })).toBeVisible();

  await expect(page.getByRole('heading', { level: 3 })).not.toHaveText('');
  const options = page.getByRole('group', { name: 'Question' }).getByRole('button');
  await expect(options).toHaveCount(4);
  await expect(options.first()).toBeEnabled();
});

test('persists bottom panel collapse state across reloads', async ({ page }) => {
  await gotoApp(page);
  await closeInfoModalIfVisible(page);
  // we need to have at least one definition learned to not automatically collapse the panel
  await markSelectedLearned(page);
  // now we can hide the bottom panel by reselecting the open tab
  await page.getByRole('button', { name: 'Definition', exact: true }).click();
  await expect(page.locator('.bottomPanel[aria-label="Bottom panel"]')).toBeHidden();
  // and reload the page
  await page.reload();
  // bottom panel should be hidden
  await expect(page.locator('.bottomPanel[aria-label="Bottom panel"]')).toBeHidden();
  await page.getByRole('button', { name: 'Filters' }).click();
  await expect(page.locator('.bottomPanel[aria-label="Bottom panel"]')).toBeVisible();
});

test('adds a definition to the track and expands it with its references', async ({ page }) => {
  const selectedId = 'mathematics/fibonacci'; // references: sequence, ...
  const expectedNodeCount = prerequisiteClosure(buildRaw(defs), selectedId).size;

  await gotoApp(page);
  await page.evaluate(() => localStorage.clear()); // initial clear
  await closeInfoModalIfVisible(page);

  await page.getByRole('button', { name: 'Filters' }).click();
  await page.getByRole('checkbox', { name: 'Group Data Structures and Algorithms' }).uncheck();
  await expect(page.getByRole('checkbox', { name: 'Include prerequisites' })).toBeChecked();
  // with nothing learned, the track is mostly not-ready, which is hidden by default
  await page.getByRole('checkbox', { name: 'Show not-ready definitions' }).check();

  const searchInput = page.getByLabel('Search definition');
  await searchInput.fill('fibonacci');
  await expect(page.getByRole('listbox', { name: 'Definition matches' })).toBeVisible();
  await page.locator(`[data-definition-id="${selectedId}"]`).click();

  await expect
    .poll(async () => page.evaluate(() => document.querySelectorAll('g.node').length))
    .toBe(expectedNodeCount);
});

test('marks a definition as learned and restores progress from localStorage', async ({ page }) => {
  await gotoApp(page);
  await page.evaluate(() => localStorage.clear()); // initial clear
  await closeInfoModalIfVisible(page);

  await markSelectedLearned(page);

  await page.getByRole('button', { name: 'Progress', exact: true }).click();
  const learnedCount = page.getByText('Definitions learned', { exact: true }).locator('+ div');
  await expect(learnedCount).toBeVisible();
  await expect(learnedCount).toHaveText(/^1 out of \d+$/);

  await expect
    .poll(async () => page.evaluate(() => JSON.parse(localStorage.getItem('definit-db.learned') ?? '[]').length))
    .toBe(1);

  await page.reload();
  await page.getByRole('button', { name: 'Progress', exact: true }).click();
  await expect(learnedCount).toBeVisible();
  await expect(learnedCount).toHaveText(/^1 out of \d+$/);
});

test('asks a question instead of "Mark as learned" and flashes red on a wrong answer', async ({ page }) => {
  await page.goto('/?groups=&ref=0&defs=mathematics%2Fobject&sel=mathematics%2Fobject');
  await page.evaluate(() => localStorage.clear());
  await closeInfoModalIfVisible(page);

  const node = defs.nodes.find((n) => n.id === 'mathematics/object');
  expect(node?.question).toBeTruthy();

  // The question replaces the "Mark as learned" button: four options A-D.
  await expect(page.getByRole('button', { name: /Mark .* as learned/ })).toHaveCount(0);
  const options = page.getByRole('group', { name: 'Question' }).getByRole('button');
  await expect(options).toHaveCount(4);
  await expect(options.first()).toBeEnabled();

  // A wrong answer flashes red around the bottom panel with an
  // "Incorrect, try again" badge, and learns nothing.
  const wrongIndex = ((node?.question?.correct ?? 0) + 1) % 4;
  await options.nth(wrongIndex).click();
  await expect(page.getByText('Incorrect, try again')).toBeVisible();
  await expect(page.locator('.definitionLoss')).toBeVisible();
  await expect
    .poll(async () => page.evaluate(() => JSON.parse(localStorage.getItem('definit-db.learned') ?? '[]').length))
    .toBe(0);

  // The correct answer marks the definition as learned.
  await options.nth(node!.question!.correct).click();
  await expect
    .poll(async () => page.evaluate(() => JSON.parse(localStorage.getItem('definit-db.learned') ?? '[]')))
    .toEqual(['mathematics/object']);
});

test('marks a learned definition as unlearned and restores the question after reload', async ({ page }) => {
  await page.goto('/?groups=&ref=0&defs=mathematics%2Fobject&sel=mathematics%2Fobject');
  await page.evaluate(() => {
    localStorage.setItem(
      'definit-db.learned',
      JSON.stringify(['mathematics/object', 'mathematics/observable']),
    );
  });
  await page.reload();
  await closeInfoModalIfVisible(page);

  const unlearnButton = page.getByRole('button', { name: 'Mark object as unlearned' });
  await expect(unlearnButton).toBeVisible();
  await expect(page.getByRole('group', { name: 'Question' })).toHaveCount(0);

  await unlearnButton.click();

  const question = page.getByRole('group', { name: 'Question' });
  await expect(question).toBeVisible();
  await expect(question.getByRole('button').first()).toBeEnabled();
  await expect(page.getByRole('heading', { level: 3, name: 'object' })).toBeVisible();
  await expect
    .poll(async () => page.evaluate(() => JSON.parse(localStorage.getItem('definit-db.learned') ?? '[]')))
    .toEqual(['mathematics/observable']);

  await page.reload();
  await closeInfoModalIfVisible(page);
  await expect(question).toBeVisible();
  await expect(question.getByRole('button').first()).toBeEnabled();
  await expect(unlearnButton).toHaveCount(0);
});

type ProgressSegment = {
  state: string;
  /** Number of definitions in this state (inline `flex-grow`). */
  count: number;
  /** Rendered width as a share of the whole bar. */
  widthShare: number;
  x: number;
  color: string;
};

async function readProgressBar(page: Page): Promise<{ segments: ProgressSegment[]; labelIsOnTop: boolean }> {
  return page.evaluate(() => {
    const button = Array.from(document.querySelectorAll<HTMLButtonElement>('.bottomMenu button')).find(
      (b) => b.textContent?.trim() === 'Progress',
    );
    const bar = button?.querySelector<HTMLElement>('.progressBar');
    const label = button?.querySelector<HTMLElement>('.tabBtnLabel');
    if (!bar || !label) throw new Error('Progress bar not found');

    const barWidth = bar.getBoundingClientRect().width;
    const labelRect = label.getBoundingClientRect();
    const labelCenter = document.elementFromPoint(
      labelRect.x + labelRect.width / 2,
      labelRect.y + labelRect.height / 2,
    );

    return {
      labelIsOnTop: label === labelCenter,
      segments: Array.from(bar.children).map((segment) => {
        const el = segment as HTMLElement;
        const rect = el.getBoundingClientRect();
        return {
          state: el.classList[1],
          count: Number(el.style.flexGrow),
          widthShare: rect.width / barWidth,
          x: rect.x,
          color: getComputedStyle(el).backgroundColor,
        };
      }),
    };
  });
}

test('renders a progress bar on the "Progress" button', async ({ page }) => {
  await gotoApp(page);
  await page.evaluate(() => localStorage.clear()); // initial clear
  await closeInfoModalIfVisible(page);

  const expectBar = async () => {
    const { segments, labelIsOnTop } = await readProgressBar(page);
    const total = segments.reduce((acc, segment) => acc + segment.count, 0);
    const xs = segments.map((segment) => segment.x);

    // Learned on the left, then ready-to-learn, pre-ready and not-ready, each
    // in a dark variant of the color of its nodes on the graph.
    expect(segments.map((segment) => segment.state)).toEqual(['learned', 'ready', 'pre-ready', 'not-ready']);
    expect(xs).toEqual([...xs].sort((a, b) => a - b));
    expect(segments.map((segment) => segment.color)).toEqual([
      'rgb(22, 101, 52)',
      'rgb(122, 92, 2)',
      'rgb(51, 65, 85)',
      'rgb(0, 0, 0)',
    ]);

    // Every segment is as wide as its share of the definitions, and the
    // label is painted on top of the bar.
    for (const segment of segments) {
      expect(segment.widthShare).toBeCloseTo(total ? segment.count / total : 0, 3);
    }
    expect(labelIsOnTop).toBe(true);
  };

  // Nothing learned: only ready and not-ready definitions.
  await expectBar();

  // Answering a definition's question moves it to the learned segment.
  await markSelectedLearned(page);
  await expect
    .poll(async () => (await readProgressBar(page)).segments[0].count)
    .toBe(1);
  await expectBar();
});

test('shares a filtered view through URL params and survives a reload', async ({ page }) => {
  test.setTimeout(90000); // multiple reloads; slow machine
  await gotoApp(page);
  await page.evaluate(() => localStorage.clear()); // initial clear
  await closeInfoModalIfVisible(page);

  // Change filters through the UI; the URL must follow.
  await page.getByRole('button', { name: 'Filters' }).click();
  await page.getByRole('checkbox', { name: 'Include prerequisites' }).uncheck();
  await page.getByRole('checkbox', { name: 'Show not-ready definitions' }).check();

  await expect(page).toHaveURL(/ref=0/);
  await expect(page).toHaveURL(/notready=1/);

  // The filtered view survives a reload (persisted in browser storage).
  await page.reload();
  await closeInfoModalIfVisible(page);
  await page.getByRole('button', { name: 'Filters' }).click();
  await expect(page.getByRole('checkbox', { name: 'Include prerequisites' })).not.toBeChecked();
  await expect(page.getByRole('checkbox', { name: 'Show not-ready definitions' })).toBeChecked();

  // A shared link without ref uses the default, even after a previous opt-out.
  await page.evaluate(() => localStorage.clear());
  await page.goto('/?notready=1');
  // Wait for the app to load before the info modal can appear, then close it.
  await expect(page.getByRole('img', { name: 'Definitions graph' })).toBeVisible();
  await closeInfoModalIfVisible(page);
  await page.getByRole('button', { name: 'Filters' }).click();
  await expect(page.getByRole('checkbox', { name: 'Show not-ready definitions' })).toBeChecked();
  await expect(page.getByRole('checkbox', { name: 'Include prerequisites' })).toBeChecked();

  // "Reset filters" restores defaults, cleans filter params from the URL and
  // clears storage (only the routing param of the selected definition, `sel`,
  // may remain).
  await page.getByRole('button', { name: 'Reset filters' }).click();
  await expect(page).not.toHaveURL(/(ref|groups|defs|learned|ready|preready|notready)=/);
  await expect(page.getByRole('checkbox', { name: 'Show not-ready definitions' })).not.toBeChecked();
  await expect(
    page.evaluate(() => localStorage.getItem('definit-db.ui.filters')),
  ).resolves.toBeNull();
});
function nodeCircle(page: Page, title: string) {
  // The `g.node` bounding box includes offset label text, so its center can
  // fall on empty SVG space; the circle itself is the reliable click target.
  return page.locator(`g.node`, { hasText: title }).locator('circle.node-circle');
}

test('routes to a definition and goes back to the previous one', async ({ page }) => {
  await gotoApp(page);
  await page.evaluate(() => localStorage.clear()); // initial clear
  await closeInfoModalIfVisible(page);
  // Let the initial camera transition (focus ring, 650ms) settle so node
  // clicks are not blocked by the moving graph.
  await page.waitForTimeout(1000);

  // Clicking a node in the visualization routes the URL to that definition.
  await nodeCircle(page, 'observable').click();
  await expect(page).toHaveURL(/sel=mathematics%2Fobservable/);
  await expect(page.getByRole('heading', { level: 3, name: 'observable' })).toBeVisible();

  // Clicking a second node pushes another history entry.
  await page.waitForTimeout(1000); // camera refocus after selection
  await nodeCircle(page, 'mathematics/problem').click();
  await expect(page).toHaveURL(/sel=mathematics%2Fproblem/);
  await expect(page.getByRole('heading', { level: 3, name: 'problem' })).toBeVisible();

  // Browser back returns to the previously viewed definition.
  await page.goBack();
  await expect(page).toHaveURL(/sel=mathematics%2Fobservable/);
  await expect(page.getByRole('heading', { level: 3, name: 'observable' })).toBeVisible();

  // Browser forward returns to the next definition again.
  await page.goForward();
  await expect(page).toHaveURL(/sel=mathematics%2Fproblem/);
  await expect(page.getByRole('heading', { level: 3, name: 'problem' })).toBeVisible();
});

test('opens a shared definition link directly', async ({ page }) => {
  await page.goto('/?sel=mathematics%2Fobservable');
  await expect(page.getByRole('img', { name: 'Definitions graph' })).toBeVisible();
  await closeInfoModalIfVisible(page);

  await expect(page.getByRole('heading', { level: 3, name: 'observable' })).toBeVisible();
  await expect(page).toHaveURL(/sel=mathematics%2Fobservable/);
});
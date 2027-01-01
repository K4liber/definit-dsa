import { useRef, useCallback, useEffect, useMemo, useState } from 'react';
import { useAppState } from './hooks/useAppState';
import { levelProgress } from './lib/graph';
import TopMenu from './components/TopMenu';
import GraphCanvas, { type GraphCanvasHandle } from './components/GraphCanvas';
import RemainingDefinitions from './components/RemainingDefinitions';
import BottomPanel from './components/BottomPanel';
import BottomMenu from './components/BottomMenu';
import InfoModal from './components/InfoModal';
import ResetConfirmModal from './components/ResetConfirmModal';

const App = () => {
  const state = useAppState();
  const graphRef = useRef<GraphCanvasHandle>(null);
  const [showRemaining, setShowRemaining] = useState(false);
  // The level of the next ready definition (Focus); its ring is the progress ring.
  const level = state.nextReadyId ? state.raw?.byId.get(state.nextReadyId)?.level : undefined;
  const { trackGraph, learned } = state;
  const focusProgress = useMemo(
    () => (level === undefined || !trackGraph ? null : levelProgress(trackGraph, level, learned)),
    [trackGraph, level, learned],
  );
  const remainingOpen = showRemaining && focusProgress !== null;
  const [celebration, setCelebration] = useState<{ id: string; level: number | null } | null>(null);
  const [wrongAnswer, setWrongAnswer] = useState<{ id: string; attempt: number } | null>(null);

  const toggleRemaining = useCallback(() => setShowRemaining((open) => !open), []);

  const handleMarkLearned = useCallback(
    (id: string) => {
      if (state.learned.has(id)) return;
      const track = state.trackGraph;
      const node = track?.nodes.find((n) => n.id === id);
      const level = node?.level ?? 0;
      const completesLevel = node && track?.nodes.every(
        (n) => (n.level ?? 0) !== level || n.id === id || state.learned.has(n.id),
      );
      setCelebration({ id, level: completesLevel ? level : null });
      state.markLearned(id);
    },
    [state.markLearned, state.trackGraph, state.learned],
  );

  const handleMarkUnlearned = useCallback(
    (id: string) => {
      setCelebration(null);
      setWrongAnswer(null);
      state.markUnlearned(id);
    },
    [state.markUnlearned],
  );

  const handleWrongAnswer = useCallback((id: string) => {
    // The attempt counter keys the overlay, so repeated wrong answers on the
    // same definition replay the animation instead of being swallowed.
    setWrongAnswer((prev) => ({ id, attempt: (prev?.attempt ?? 0) + 1 }));
  }, []);

  const handleNodeClick = useCallback(
    (id: string) => {
      setShowRemaining(false);
      state.selectLeaf(id);
      requestAnimationFrame(() => {
        graphRef.current?.focusRingOfNode(id);
      });
    },
    [state.selectLeaf],
  );

  const handleDepClick = useCallback(
    (id: string) => {
      state.selectLeaf(id);
      requestAnimationFrame(() => {
        graphRef.current?.focusRingOfNode(id);
      });
    },
    [state.selectLeaf],
  );

  const handleFocus = useCallback(() => {
    setShowRemaining(false);
    state.focusMode();

    requestAnimationFrame(() => {
      setTimeout(() => {
        const nextId = state.nextReadyId;
        if (nextId) {
          graphRef.current?.focusRingOfNode(nextId);
        } else {
          graphRef.current?.focusHighestActiveRing();
        }
      }, 50);
    });
  }, [state.focusMode, state.nextReadyId]);

  const handleOverview = useCallback(() => {
    if (!state.rendered) return;
    const maxLevel = Math.max(0, ...state.rendered.nodes.map((n) => n.level ?? 0));
    graphRef.current?.focusRing(maxLevel);
  }, [state.rendered]);

  const handleResetProgress = useCallback(() => {
    if (state.learned.size === 0) return;
    state.setResetConfirmOpen(true);
  }, [state.learned.size, state.setResetConfirmOpen]);

  useEffect(() => {
    setShowRemaining(false);
    setWrongAnswer(null);
    if (state.selectedLeafId) {
      requestAnimationFrame(() => {
        graphRef.current?.focusRingOfNode(state.selectedLeafId!);
      });
    }
  }, [state.selectedLeafId]);

  // Initial focus after first render
  const initialFocusDone = useRef(false);
  useEffect(() => {
    if (state.rendered && !initialFocusDone.current) {
      initialFocusDone.current = true;
      requestAnimationFrame(() => {
        if (state.selectedLeafId) {
          graphRef.current?.focusRingOfNode(state.selectedLeafId);
        } else {
          graphRef.current?.focusHighestActiveRing();
        }
      });
    }
  }, [state.rendered, state.selectedLeafId]);

  const handleBottomMenuTabClick = useCallback(
    (tab: import('./types').BottomTab) => {
      const isSameTab = state.activeTab === tab;

      if (remainingOpen || state.panelCollapsed) {
        setShowRemaining(false);
        state.setPanelCollapsed(false);
        state.setActiveTab(tab);
        return;
      }

      // Panel is expanded
      if (isSameTab) {
        // Turn all tabs off and collapse
        state.setActiveTab(null);
        state.setPanelCollapsed(true);
      } else {
        state.setActiveTab(tab);
      }
    },
    [remainingOpen, state.activeTab, state.panelCollapsed, state.setActiveTab, state.setPanelCollapsed],
  );

  return (
    <div id="app">
      <div className="viewport">
        {celebration && state.learned.has(celebration.id) && (
          <div
            key={celebration.id}
            className={`learnCelebration ${celebration.level === null ? 'definitionWin' : 'levelWin'}`}
            role="status"
            onAnimationEnd={(event) => {
              if (event.target === event.currentTarget) setCelebration(null);
            }}
          >
            <span className="winBadge">
              <svg aria-hidden="true" width="18" height="18" viewBox="0 0 20 20" fill="none">
                <path d="M4 10l4 4 8-9" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" />
              </svg>
              {celebration.level === null ? 'Learned!' : `Level ${celebration.level} complete!`}
            </span>
          </div>
        )}
        {wrongAnswer && !state.learned.has(wrongAnswer.id) && (
          <div
            key={wrongAnswer.attempt}
            className="learnCelebration definitionLoss"
            role="status"
            onAnimationEnd={(event) => {
              if (event.target === event.currentTarget) setWrongAnswer(null);
            }}
          >
            <span className="winBadge">
              <svg aria-hidden="true" width="18" height="18" viewBox="0 0 20 20" fill="none">
                <path d="M5 5l10 10M15 5L5 15" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" />
              </svg>
              Incorrect, try again
            </span>
          </div>
        )}
        <button
          className="infoFab"
          type="button"
          aria-label="Show info"
          title="Info"
          onClick={() => state.setInfoOpen(true)}
        >
          i
        </button>

        <InfoModal open={state.infoOpen} onClose={() => state.setInfoOpen(false)} />

        <ResetConfirmModal
          open={state.resetConfirmOpen}
          onConfirm={() => state.resetProgress()}
          onCancel={() => state.setResetConfirmOpen(false)}
        />

        <TopMenu
          hasLearned={state.learned.size > 0}
          onFocus={handleFocus}
          onOverview={handleOverview}
          onResetProgress={handleResetProgress}
        />

        <div className={`mainPanel ${remainingOpen || !state.panelCollapsed ? 'expanded' : ''}`}>
          <GraphCanvas
            ref={graphRef}
            graph={state.rendered}
            track={state.trackGraph}
            focusLevel={level}
            recentLevels={state.filters.visualization.recentLevels}
            learned={state.learned}
            selectedNodeId={state.selectedLeafId}
            onNodeClick={handleNodeClick}
            onProgressRingClick={toggleRemaining}
          />

          {remainingOpen && focusProgress && (
            <RemainingDefinitions
              remaining={focusProgress.remaining}
              selectedId={state.selectedLeafId}
              onSelect={handleNodeClick}
            />
          )}

          <BottomPanel
            expanded={!remainingOpen && !state.panelCollapsed}
            activeTab={state.activeTab ?? 'definition'}
            selectedNode={state.selectedNode}
            renderedNodes={state.rendered?.nodes ?? []}
            learned={state.learned}
            onMarkLearned={handleMarkLearned}
            onMarkUnlearned={handleMarkUnlearned}
            onWrongAnswer={handleWrongAnswer}
            onDepClick={handleDepClick}
            raw={state.raw}
            rendered={state.rendered}
            trackGraph={state.trackGraph}
            trackFilters={state.filters.track}
            visualizationFilters={state.filters.visualization}
            onSetTrackFilters={state.setTrackFilters}
            onSetVisualizationFilters={state.setVisualizationFilters}
            onResetFilters={state.resetFilters}
            searchQuery={state.searchQuery}
            searchMatches={state.searchMatches}
            onSearchChange={state.setSearchQuery}
            onSelectDefinition={handleNodeClick}
          />
        </div>

        <BottomMenu
          panelCollapsed={state.panelCollapsed}
          activeTab={remainingOpen ? null : state.activeTab}
          trackGraph={state.trackGraph}
          learned={state.learned}
          onTabClick={handleBottomMenuTabClick}
        />
      </div>
    </div>
  );
};

export default App;

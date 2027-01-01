import { useRef, useEffect } from 'react';
import type { DefNode } from '../types';
import { learnStateForNode, renderMdToHtml } from '../lib/graph';

type Props = {
  node: DefNode | null;
  renderedNodes: DefNode[];
  learned: Set<string>;
  onMarkLearned: (id: string) => void;
  onMarkUnlearned: (id: string) => void;
  onWrongAnswer: (id: string) => void;
  onDepClick: (id: string) => void;
};

const OPTION_LETTERS = ['A', 'B', 'C', 'D'] as const;

/** Ids of the definitions referenced in markdown, so question links render as clickable dependencies. */
function referencedIds(md: string): string[] {
  const ids = new Set<string>();
  for (const match of md.matchAll(/\[([^\]]+)\]\(([^)]+)\)/g)) {
    ids.add(match[2].trim());
  }
  return [...ids];
}

const DefinitionTab: React.FC<Props> = ({
  node,
  renderedNodes,
  learned,
  onMarkLearned,
  onMarkUnlearned,
  onWrongAnswer,
  onDepClick,
}) => {
  const bodyRef = useRef<HTMLDivElement>(null);
  const sectionRef = useRef<HTMLElement>(null);
  const lastNodeIdRef = useRef<string | null>(null);

  // Bind dep click handlers after rendering HTML (definition content and question)
  useEffect(() => {
    if (!sectionRef.current) return;
    const els = sectionRef.current.querySelectorAll<HTMLElement>('span.dep[data-dep]');
    els.forEach((el) => {
      el.onclick = (ev) => {
        ev.preventDefault();
        ev.stopPropagation();
        const id = el.dataset.dep;
        if (id) onDepClick(id);
      };
    });
  });

  // Reset the scroll position of the definition content whenever the
  // displayed definition changes. The scroll container is the bottom panel
  // content (`.bottomPanelContent`), which persists across definition swaps:
  // without this reset it keeps the previous definition's scroll offset and
  // the new (usually shorter) content appears scrolled past its end with no
  // way to scroll back up. Plain assignment (not scrollTo) for jsdom
  // compatibility in tests.
  useEffect(() => {
    if (node?.id === lastNodeIdRef.current) return;
    lastNodeIdRef.current = node?.id ?? null;
    const container = bodyRef.current?.closest('.bottomPanelContent');
    if (container) container.scrollTop = 0;
  }, [node?.id]);

  if (!node) {
    return (
      <section className="panelSection viewer" aria-labelledby="definition-title">
        <h3 id="definition-title">Content</h3>
        <div className="viewerBody" role="region" aria-label="Definition content">
          <p style={{ margin: 0, color: '#a9b4c0' }}>Select a definition to show the content.</p>
        </div>
      </section>
    );
  }

  const state = learnStateForNode(node, learned);
  const isReady = state === 'ready';
  const isLearned = state === 'learned';
  const html = renderMdToHtml(node.content || '(no content)', node.deps ?? [], renderedNodes);

  const question = node.question;
  const questionDeps = question ? referencedIds(question.text) : [];
  const questionHtml = question ? renderMdToHtml(question.text, questionDeps, renderedNodes) : '';
  // Options render references as plain label text (no dep links): a link inside
  // a button would be a nested interactive element and would navigate away
  // instead of answering when clicked.
  const optionHtml = question
    ? question.options.map((option) => renderMdToHtml(option, [], renderedNodes))
    : [];

  const handleAnswer = (index: number) => {
    if (!question) return;
    if (index === question.correct) {
      onMarkLearned(node.id);
    } else {
      onWrongAnswer(node.id);
    }
  };

  const field = node.id.split('/')[0] ?? node.id;
  const metaParts = [`field: ${field}`];
  if (node.aliases && node.aliases.length > 0) {
    metaParts.push(`aliases: ${node.aliases.join(', ')}`);
  }

  return (
    <section ref={sectionRef} className="panelSection viewer" aria-labelledby="definition-title">
      <h3 id="definition-title">{node.title}</h3>
      <div
        className="path"
        style={{ display: 'block' }}
      >
        {metaParts.join(', ')}
      </div>
      <div
        ref={bodyRef}
        className="viewerBody"
        role="region"
        aria-label="Definition content"
        dangerouslySetInnerHTML={{ __html: html }}
      />
      <div className="viewerActions">
        {isLearned && (
          <button
            type="button"
            className="btn"
            aria-label={`Mark ${node.title} as unlearned`}
            onClick={() => onMarkUnlearned(node.id)}
          >
            Mark as unlearned
          </button>
        )}
        {!isLearned && question && (
          <div className="questionBlock" role="group" aria-label="Question">
            <div className="questionText" dangerouslySetInnerHTML={{ __html: questionHtml }} />
            <div className="questionOptions">
              {question.options.map((option, index) => (
                <button
                  key={index}
                  type="button"
                  className="btn questionOption"
                  disabled={!isReady}
                  onClick={() => handleAnswer(index)}
                >
                  <span className="optionLetter">{OPTION_LETTERS[index]})</span>
                  <span className="optionText" dangerouslySetInnerHTML={{ __html: optionHtml[index] }} />
                </button>
              ))}
            </div>
          </div>
        )}
        {!isLearned && !question && (
          <button
            className="btn"
            aria-label={`Mark ${node.title} as learned`}
            disabled={!isReady}
            onClick={() => onMarkLearned(node.id)}
          >
            Mark as learned
          </button>
        )}
      </div>
    </section>
  );
};

export default DefinitionTab;

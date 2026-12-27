import { useEffect, useRef, useCallback, useImperativeHandle, forwardRef } from 'react';
import * as d3 from 'd3';
import type { DefGraph, DefNode, LearnState } from '../types';
import {
  NODE_LABEL_OFFSET,
  GROUPED_LEVELS_ID,
  groupEarlierLevels,
  radialLayout,
  learnStateForNode,
  colorForLearnState,
  computeVisibleSet,
  levelProgress,
  ringSegments,
  type RadialLayout,
  type RingSegment,
} from '../lib/graph';

export type GraphCanvasHandle = {
  focusRing: (level: number) => void;
  focusRingOfNode: (id: string) => void;
  focusHighestActiveRing: () => void;
};

type Props = {
  graph: DefGraph | null;
  track: DefGraph | null;
  focusLevel: number | undefined;
  recentLevels: number;
  learned: Set<string>;
  selectedNodeId: string | null;
  onNodeClick: (id: string) => void;
  /** The ring of the Focus level was clicked. */
  onProgressRingClick: () => void;
};

const GraphCanvas = forwardRef<GraphCanvasHandle, Props>(
  ({ graph, track, focusLevel, recentLevels, learned, selectedNodeId, onNodeClick, onProgressRingClick }, ref) => {
    const svgRef = useRef<SVGSVGElement>(null);
    const gRootRef = useRef<d3.Selection<SVGGElement, unknown, null, undefined> | null>(null);
    const gRingsRef = useRef<d3.Selection<SVGGElement, unknown, null, undefined> | null>(null);
    const gLinksRef = useRef<d3.Selection<SVGGElement, unknown, null, undefined> | null>(null);
    const gNodesRef = useRef<d3.Selection<SVGGElement, unknown, null, undefined> | null>(null);
    const zoomRef = useRef<d3.ZoomBehavior<SVGSVGElement, unknown> | null>(null);
    const layoutRef = useRef<RadialLayout | null>(null);
    const graphRef = useRef<DefGraph | null>(null);
    const hoveredLevelRef = useRef<number | null>(null);

    const W = useCallback(() => svgRef.current?.clientWidth ?? 800, []);
    const H = useCallback(() => svgRef.current?.clientHeight ?? 600, []);

    // Initialize SVG groups and zoom
    useEffect(() => {
      if (!svgRef.current) return;
      const svg = d3.select(svgRef.current);

      // Clear any previous content
      svg.selectAll('*').remove();

      const gRoot = svg.append('g');
      const gRings = gRoot.append('g').attr('class', 'rings');
      const gLinks = gRoot.append('g').attr('class', 'links');
      const gNodes = gRoot.append('g').attr('class', 'nodes');

      gRootRef.current = gRoot;
      gRingsRef.current = gRings;
      gLinksRef.current = gLinks;
      gNodesRef.current = gNodes;

      const zoom = d3
        .zoom<SVGSVGElement, unknown>()
        .scaleExtent([0.1, 6])
        .on('zoom', (ev: d3.D3ZoomEvent<SVGSVGElement, unknown>) => {
          gRoot.attr('transform', ev.transform.toString());
        });

      svg.call(zoom);
      zoomRef.current = zoom;
    }, []);

    const applyRingHighlight = useCallback(() => {
      const gRings = gRingsRef.current;
      if (!gRings) return;

      let level: number | null = hoveredLevelRef.current;

      if (level === null && selectedNodeId && graphRef.current) {
        const n = graphRef.current.nodes.find((x) => x.id === selectedNodeId);
        level = n?.level ?? null;
      }

      gRings
        .selectAll<SVGCircleElement, { level: number; r: number }>('circle.ring')
        .classed('hovered', (d) => level !== null && d.level === level);
    }, [selectedNodeId]);

    const focusRing = useCallback(
      (level: number) => {
        if (!svgRef.current || !zoomRef.current || !layoutRef.current) return;
        const layout = layoutRef.current;
        const r = layout.base + Math.max(0, Math.min(level, layout.maxLevel) - layout.firstLevel) * layout.ringGap;
        const pad = 60;
        const width = W();
        const height = H();
        const ringWidth = 2 * (layout.halfWidths[level] ?? r) + pad;
        const scale = Math.max(0.12, Math.min(6, width / ringWidth, height / (2 * r + pad)));
        const tx = width / 2 - layout.cx * scale;
        const ty = height / 2 - layout.cy * scale;

        const svg = d3.select(svgRef.current);
        svg
          .transition()
          .duration(650)
          .call(
            zoomRef.current.transform as any,
            d3.zoomIdentity.translate(tx, ty).scale(scale),
          );
      },
      [W, H],
    );

    const focusRingOfNode = useCallback(
      (id: string) => {
        if (!graphRef.current) return;
        const n = graphRef.current.nodes.find((x) => x.id === id);
        if (n) focusRing(n.level ?? 0);
      },
      [focusRing],
    );

    const focusHighestActiveRing = useCallback(() => {
      if (!graphRef.current) return;
      const g = graphRef.current;
      const maxLevel = Math.max(0, ...g.nodes.map((n) => n.level ?? 0));
      let best = maxLevel;
      for (let level = maxLevel; level >= 0; level--) {
        const has = g.nodes.some((n) => {
          if ((n.level ?? 0) !== level) return false;
          const s = learnStateForNode(n, learned);
          return s === 'ready' || s === 'learned';
        });
        if (has) {
          best = level;
          break;
        }
      }
      focusRing(best);
      hoveredLevelRef.current = best;
      applyRingHighlight();
    }, [learned, focusRing, applyRingHighlight]);

    useImperativeHandle(ref, () => ({
      focusRing,
      focusRingOfNode,
      focusHighestActiveRing,
    }), [focusRing, focusRingOfNode, focusHighestActiveRing]);

    // Draw graph whenever graph or learned changes
    useEffect(() => {
      if (!graph || !track || !gRingsRef.current || !gLinksRef.current || !gNodesRef.current) return;

      const gRings = gRingsRef.current;
      const gLinks = gLinksRef.current;
      const gNodes = gNodesRef.current;

      graphRef.current = graph;

      const view = groupEarlierLevels(graph, track, focusLevel, recentLevels, learned);
      const width = W();
      const height = H();
      const layout = radialLayout(view, width, height, view.firstLevel);
      const previous = layoutRef.current;
      layoutRef.current = layout;
      if (view.groupedCount) {
        layout.pos.set(GROUPED_LEVELS_ID, { x: layout.cx, y: layout.cy });
      }
      if (previous && (previous.firstLevel !== view.firstLevel ||
          previous.pos.has(GROUPED_LEVELS_ID) !== layout.pos.has(GROUPED_LEVELS_ID))) {
        focusRing(focusLevel ?? layout.maxLevel);
      }

      const visibleNodeIds = computeVisibleSet(graph, learned);

      const fillFor = (d: DefNode) => {
        const base = learnStateForNode(d, learned);
        const s: LearnState = base === 'not-ready' && visibleNodeIds.has(d.id) ? 'pre-ready' : base;
        return colorForLearnState(s);
      };

      const stateFor = (d: DefNode): LearnState => {
        const base = learnStateForNode(d, learned);
        return base === 'not-ready' && visibleNodeIds.has(d.id) ? 'pre-ready' : base;
      };

      // Rings
      const ringData = d3.range(layout.firstLevel, view.nodes.length ? layout.maxLevel + 1 : 0)
        .filter((level) => !view.levels.has(level))
        .map((level) => ({
          level,
          r: layout.base + (level - layout.firstLevel) * layout.ringGap,
        }));

      gRings
        .selectAll<SVGCircleElement, { level: number; r: number }>('circle.ring')
        .data(ringData, (d) => String(d.level))
        .join((enter) => enter.append('circle').attr('class', 'ring'))
        .attr('cx', layout.cx)
        .attr('cy', layout.cy)
        .attr('r', (d) => d.r)
        .classed('progress', (d) => d.level === focusLevel);

      applyRingHighlight();

      // Progress ring: the ring of the Focus level, colored by its definitions
      // in place of a separate progress bar.
      const focusNodes = focusLevel === undefined ? [] : view.nodes.filter((n) => n.level === focusLevel);
      const focusRingData = ringData.find((d) => d.level === focusLevel);
      const segments = focusRingData
        ? ringSegments(focusNodes, layout.pos, { x: layout.cx, y: layout.cy }, focusRingData.r)
        : [];
      const colorOf = new Map(focusNodes.map((n) => [n.id, fillFor(n)] as const));
      const progress = focusLevel === undefined ? null : levelProgress(track, focusLevel, learned);

      gRings
        .selectAll<SVGPathElement, RingSegment>('path.ringSegment')
        .data(segments, (d) => d.id)
        .join((enter) => {
          const path = enter.append('path').attr('class', 'ringSegment');
          path.append('title');
          return path;
        })
        .attr('d', (d) => d.d)
        .attr('stroke', (d) => colorOf.get(d.id) ?? null)
        .on('mouseenter', () => {
          hoveredLevelRef.current = focusLevel ?? null;
          applyRingHighlight();
        })
        .on('mouseleave', () => {
          hoveredLevelRef.current = null;
          applyRingHighlight();
        })
        .on('click', (event: MouseEvent) => {
          event.preventDefault();
          event.stopPropagation();
          onProgressRingClick();
        })
        .select('title')
        .text(
          progress
            ? `Level ${focusLevel}: ${progress.count} of ${progress.total} learned.\nClick to see the remaining definitions`
            : '',
        );

      // Edges
      type Edge = typeof view.edges[number];

      const edgePath = (d: Edge) => {
        const s = layout.pos.get(d.source);
        const t = layout.pos.get(d.target);
        if (!s || !t) return '';
        const mx = (s.x + t.x) / 2;
        const my = (s.y + t.y) / 2;
        const k = 0.55;
        const cx = mx + (layout.cx - mx) * k;
        const cy = my + (layout.cy - my) * k;
        return `M${s.x},${s.y} Q${cx},${cy} ${t.x},${t.y}`;
      };

      const linkSel = gLinks
        .selectAll<SVGPathElement, Edge>('path.link')
        .data(view.edges, (d) => `${d.source}->${d.target}`)
        .join((enter) =>
          enter
            .append('path')
            .attr('class', 'link')
            .attr('fill', 'none')
            .attr('stroke-linecap', 'round')
            .attr('stroke-linejoin', 'round'),
        );

      linkSel
        .attr('d', edgePath)
        .classed('link-on', (d) => d.active)
        .classed('link-off', (d) => !d.active);

      const count = view.groupedCount;
      const summary = `${count} learned definition${count === 1 ? '' : 's'} in ${view.levels.size} completed level${view.levels.size === 1 ? '' : 's'}`;
      const center = gNodes.selectAll<SVGGElement, string>('g.groupedLevels')
        .data(count ? [summary] : [])
        .join((enter) => {
          const g = enter.append('g').attr('class', 'groupedLevels');
          g.append('circle').attr('fill', colorForLearnState('learned'))
            .attr('stroke', '#86efac').attr('stroke-width', 2);
          g.append('text').attr('text-anchor', 'middle').attr('dy', '0.35em')
            .attr('font-size', 24).attr('font-weight', 700).attr('fill', '#062a18');
          g.append('title');
          return g;
        })
        .attr('transform', `translate(${layout.cx},${layout.cy})`)
        .attr('aria-label', summary);
      center.select('circle').attr('r', Math.max(38, 10 + String(count).length * 8));
      center.select('text').text(count);
      center.select('title').text(summary);

      // Nodes
      const nodeSel = gNodes
        .selectAll<SVGGElement, DefNode>('g.node')
        .data(view.nodes, (d) => d.id)
        .join((enter) => {
          const g = enter.append('g').attr('class', 'node');
          g.append('circle').attr('class', 'node-circle').attr('r', 8);
          g.append('circle').attr('class', 'leaf-underline').attr('r', 15);
          g.append('text').attr('dy', 5);
          g.append('title');
          return g;
        });

      nodeSel
        .select('title')
        .text((d: DefNode) => `${d.title} (level: ${d.absLevel ?? d.level ?? 0})\n${d.id}`);

      nodeSel
        .on('mouseenter', (ev: MouseEvent, d: DefNode) => {
          d3.select(ev.currentTarget as SVGGElement).classed('hovering', true);
          hoveredLevelRef.current = d.level ?? 0;
          applyRingHighlight();
        })
        .on('mouseleave', (ev: MouseEvent) => {
          d3.select(ev.currentTarget as SVGGElement).classed('hovering', false);
          hoveredLevelRef.current = null;
          applyRingHighlight();

          if (selectedNodeId) {
            gNodes
              .selectAll<SVGGElement, DefNode>('g.node')
              .filter((n) => n.id === selectedNodeId)
              .classed('hovering', true);
          }
        })
        .on('click', (ev: MouseEvent, d: DefNode) => {
          ev.preventDefault();
          ev.stopPropagation();
          onNodeClick(d.id);
        });

      if (selectedNodeId) {
        gNodes
          .selectAll<SVGGElement, DefNode>('g.node')
          .classed('hovering', (n) => hoveredLevelRef.current === null && n.id === selectedNodeId);
      }

      nodeSel.attr('transform', (d) => {
        const p = layout.pos.get(d.id)!;
        return `translate(${p.x},${p.y})`;
      });

      nodeSel
        .select<SVGCircleElement>('circle.node-circle')
        .attr('fill', fillFor)
        .attr('opacity', 1);

      nodeSel
        .select<SVGCircleElement>('circle.leaf-underline')
        .attr('fill', 'none')
        .attr('stroke', fillFor)
        .attr('stroke-width', 2)
        .attr('opacity', 0.9);

      nodeSel
        .select<SVGTextElement>('text')
        .attr('text-anchor', (d) => layout.pos.get(d.id)!.x < layout.cx ? 'end' : 'start')
        .attr('dx', (d) => layout.pos.get(d.id)!.x < layout.cx ? -NODE_LABEL_OFFSET : NODE_LABEL_OFFSET)
        .text((d: DefNode) => d.title)
        .attr('fill', '#e6edf3')
        .attr('opacity', (d: DefNode) => (stateFor(d) === 'not-ready' ? 0.22 : 1));
    }, [graph, track, focusLevel, recentLevels, learned, selectedNodeId, onNodeClick, onProgressRingClick, W, H, applyRingHighlight, focusRing]);

    return (
      <div className="canvasArea">
        <div className="canvasWrap">
          <svg
            ref={svgRef}
            role="img"
            aria-label="Definitions graph"
          />
        </div>
      </div>
    );
  },
);

GraphCanvas.displayName = 'GraphCanvas';

export default GraphCanvas;

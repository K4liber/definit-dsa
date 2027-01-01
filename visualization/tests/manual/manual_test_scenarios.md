## Manual test scenarios

### #1 **Field folder checkbox toggles all nested definitions**

**Importance**: Critical

**Manual test scenario**

In the Filters tab, uncheck a field folder (e.g. `mathematics`) and verify that all definitions under that folder disappear from the rendered graph. Check the same folder again and verify that all of its definitions return.

### #2 **Node colors match the four learning states**

**Importance**: High

**Manual test scenario**

Inspect nodes in the graph and verify that each learning state uses the expected color: learned, ready, pre-ready, and not-ready.

### #3 **Graph canvas renders every definition node**

**Importance**: Critical

**Manual test scenario**

Load the app and verify that the graph canvas renders the full set of definition nodes from `defs.json` when no search or filter narrows the dataset.

### #4 **Graph canvas renders dependency directions correctly**

**Importance**: Critical

**Manual test scenario**

Inspect several known prerequisite relationships in the graph and verify that each directed edge connects a definition to its prerequisite in the correct direction.

### #5 **Nodes are arranged into visible concentric level rings**

**Importance**: Critical

**Manual test scenario**

Verify that nodes are visually arranged into concentric rings and that each ring corresponds to a graph level in the SVG canvas.
Check level 0 with both courses enabled and then with only DSA enabled. The circles should not touch,
the spacing should be uniform all the way around the ring, and labels should extend away from the center.

### #6 **Learned nodes change to the learned color**

**Importance**: Critical

**Manual test scenario**

Mark a ready definition as learned and verify that the corresponding node changes to the learned color in the graph.

### #7 **Clicking a node gives it focus**

**Importance**: High

**Manual test scenario**

Click a definition node and verify that the viewport visually focuses that node and centers its level ring.

### #8 **Clicking a different node updates the visual focus**

**Importance**: High

**Manual test scenario**

After focusing one node, click a different node and verify that the viewport focus updates to the newly selected node.

### #9 **Hovering a node highlights its level ring**

**Importance**: High

**Manual test scenario**

Hover over a definition node and verify that the entire ring for that node's level becomes highlighted.

### #10 **Hover highlight moves when the pointer changes nodes**

**Importance**: High

**Manual test scenario**

Move the pointer from one node to another and verify that the ring highlight follows the hovered node and clears from the previous one.

### #11 **Initial startup view visually focuses the next ready node**

**Importance**: High

**Manual test scenario**

Reload the app with default state and verify that the initial viewport visually focuses the next ready-to-learn node or its ring.

#### Progress ring

The ring of the level that **Focus** targets is the progress bar of that level: every definition colors the ring from halfway to its left
neighbour to halfway to its right one, in the color of the node, with a clear stretch around the node itself. As you learn, the ring
turns green. The ring follows **Focus**, even while browsing another ring, and only the definitions shown on it get an arc: hidden ones
leave none, blocked ones are grey. Finish the level and check that the next ready definition's ring takes over, or that no ring is
colored when Focus has no target. Hover the ring to read the level and the learned fraction, which counts learned and ready
definitions from that track level, including hidden learned nodes but excluding blocked nodes. Click the ring to see the remaining
ready definitions. Click again to restore the previous panel, or select an item to open its definition. No separate level bar is shown
below the graph.

### #12 **Edges style based on prerequisite status**

**Importance**: Medium

**Manual test scenario**

Verify that:
- edges connected to learned prerequisites use the intended active or "on" visual style.
- edges connected to unlearned prerequisites use the intended inactive or "off" visual style, such as a dashed or subtler appearance.

### #13 **Edges are rendered as inward-curving paths**

**Importance**: Medium

**Manual test scenario**

Inspect the graph and verify that edges are drawn as curved paths that arc toward the center rather than as straight line segments.

### #14 **Layout remains usable on a narrow desktop viewport**

**Importance**: Medium

**Manual test scenario**

Resize the browser window to a narrow desktop width and verify that the controls remain usable and the graph stays navigable.

### #15 **Layout remains usable on a mobile device**

**Importance**: Medium

**Manual test scenario**

Open the app on a mobile device or emulator and verify that the interface remains usable and the graph can still be navigated.

### Learning celebrations

Select only `object` and `observable` with prerequisites off. Mark one as learned and check that the green checkmark and a green outline around the definition panel fade together without delaying the next definition. The graph and menus should not glow. Mark the other and check for a longer green Level 0 celebration around the app instead, in the green of a finished definition (yellow is the color of ready to learn). Reloading or changing filters must not replay it. With reduced motion enabled, only the badge should fade in and out.

### Progress views

Select a single definition with **Include prerequisites** off. Open Progress and verify that Filtered progress shows only that track. Switch to Overall progress and verify that the counts cover the entire database, including hidden definitions. A group is complete only after all its topics and their prerequisites are learned. Use the left and right arrow keys to switch views.

### #16 **Progress button shows the learning-state bar**

**Importance**: High

**Manual test scenario**

Hover over the "Progress" button and verify that the bar consists of up to four segments — dark green (learned) on the left, then dark yellow (ready to learn), dark grey (pre-ready) and black (not ready) — whose widths match the percentages in the tooltip. Mark a definition as learned and change the track filters, and verify that the segments are resized accordingly. Verify that the "Progress" label stays readable on top of every segment, also on hover and when the tab is active.

### #17 **Questions instead of "Mark as learned"**

**Importance**: High

**Manual test scenario**

Open a definition (e.g. `object`) and verify that one question with four answer options A-D appears instead of the "Mark as learned" button, and that the references in the question text to already-learned definitions are clickable. Click a wrong option and verify that a red glow flashes around the whole bottom panel, that an "Incorrect, try again" badge appears in the style of the green "Learned!" badge, and that nothing is marked as learned; then click the correct option and verify the usual green learning celebration. Verify that a not-ready definition shows its question with disabled options.

Reselect the learned definition and verify that "Mark as unlearned" appears instead of the question. Click it and verify that the same definition stays selected, its question returns with enabled options when its prerequisites are learned, and its learned marker disappears from the graph and progress counts. Reload and verify that the definition is still unlearned and other learned definitions are unchanged. Answer the question correctly again and verify that the definition becomes learned again.

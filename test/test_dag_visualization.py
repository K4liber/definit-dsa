import os
from pathlib import Path

import pytest
from definit.db.md import DatabaseMd
from definit.definition.definition_key import DefinitionKey


# TODO: should be rather a part of definit itself as a script, to be moved there
@pytest.mark.skip(
    reason="Manual test: generates and displays the DAG of a single definition ('directed_acyclic_graph')."
)
def test_generate_dag_visualization() -> None:
    # Manual test: creates dag_definition_<name>.png in the current working directory and opens the plot window.
    import matplotlib.pyplot as plt  # noqa: PLC0415
    import networkx as nx  # noqa: PLC0415

    db_path = Path(__file__).resolve().parents[1] / "src" / "definit_db" / "data_md"
    db_md = DatabaseMd(data_md_path=db_path, load_cache=True)
    index = db_md.get_index()
    dag = db_md.get_dag(definition_keys=index)
    edges = list(dag.edges)
    # The root can be overridden through the environment so any definition can be rendered without editing the test.
    root = DefinitionKey(
        name=os.environ.get("DEFINIT_DAG_ROOT", "directed_acyclic_graph"),
        field=os.environ.get("DEFINIT_DAG_FIELD", "mathematics"),
    )
    # Edges point from a definition to its dependencies: collect everything reachable from the root.
    descendants: set[DefinitionKey] = {root}
    queue: list[DefinitionKey] = [root]
    while queue:
        key = queue.pop()
        for node_from, node_to in edges:
            if node_from == key and node_to not in descendants:
                descendants.add(node_to)
                queue.append(node_to)

    # Levels are determined by the descendants only, so they stay valid for the extracted subgraph.
    key_to_level = {definition.key: level for definition, level in dag.get_definition_levels()}
    graph = nx.DiGraph()
    for node_from, node_to in edges:
        if node_from in descendants and node_to in descendants:
            graph.add_edge(node_from, node_to)

    # Levels are absolute database-wide, so the subgraph may skip some of them: the levels in use are sorted
    # and compressed to contiguous rows (row 0 is the bottom row; the root sits on the top row). Within a level
    # the nodes are ordered by name so the layout is deterministic.
    level_to_nodes: dict[int, list[DefinitionKey]] = {}
    for key in sorted(graph.nodes, key=lambda key: key.name):
        level_to_nodes.setdefault(key_to_level[key], []).append(key)
    levels_sorted = sorted(level_to_nodes)
    level_to_row = {level: row for row, level in enumerate(levels_sorted)}
    no_levels = len(levels_sorted)
    fields = sorted({key.field for key in graph.nodes})

    # Vertical spacing: the margin between two levels is half the height of a node, so one level pitch is
    # 1.5 node heights. A node box (10 pt font, rounded, pad 0.3) is about 16 pt tall, which makes the pitch
    # 24 pt = 1/3 inch. Horizontal spacing: the nodes of a level are justified over the full image width, so
    # a level with n nodes places them at the slot centers (i + 0.5) / n of the width. A generous width per
    # node in the widest row keeps the 10-pt label boxes apart.
    node_height_in = 16 / 72
    level_pitch_in = 1.5 * node_height_in
    fig_width = max(8.0, 2.2 * max((len(nodes) for nodes in level_to_nodes.values()), default=1))
    margin_top_in = 0.6 + 0.25 * max(len(fields) - 1, 0)  # title, plus the legend when there are several fields
    margin_bottom_in = node_height_in
    fig_height = margin_top_in + margin_bottom_in + no_levels * level_pitch_in
    fig = plt.figure(figsize=(fig_width, fig_height))
    # One data unit is exactly one inch on both axes, so the layout is honored as computed in the saved image.
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, fig_width)
    ax.set_ylim(0, fig_height)

    pos: dict[DefinitionKey, tuple[float, float]] = {}
    for level, nodes in level_to_nodes.items():
        y = margin_bottom_in + (level_to_row[level] + 0.5) * level_pitch_in
        for i, key in enumerate(nodes):
            pos[key] = ((i + 0.5) * fig_width / len(nodes), y)
    nx.draw_networkx_edges(graph, pos, ax=ax, arrows=False)

    level_to_y = {level: pos[nodes[0]][1] for level, nodes in level_to_nodes.items()}
    # Level guides sit behind nodes and edges so they never cut through a label.
    for y in level_to_y.values():
        ax.axhline(y=y, color="gray", linestyle="--", alpha=0.2, zorder=0)

    # Deterministic light palette (assigned in order of appearance) so black labels stay legible on every node.
    light_palette = ["#a8d8a8", "#ffd8a8", "#a8c8ff", "#f0a8d0", "#fff0a8", "#d0a8ff"]
    field_to_color: dict[str, str] = {}

    def get_color(field: str) -> str:
        if field not in field_to_color:
            field_to_color[field] = light_palette[len(field_to_color) % len(light_palette)]
        return field_to_color[field]

    # Nodes are labels with a rounded box: the box auto-sizes to the text in display space,
    # so it never degenerates into a sliver regardless of the data-unit aspect ratio.
    for key in graph.nodes:
        x, y = pos[key]
        ax.text(
            x,
            y,
            key.name,
            fontsize=10,
            ha="center",
            va="center",
            color="black",
            bbox=dict(
                boxstyle="round,pad=0.3",
                facecolor=get_color(key.field),
                edgecolor="black",
                linewidth=2 if key == root else 1,
            ),
        )

    if len(fields) > 1:
        legend_handles = [
            plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=get_color(field), markersize=10, label=field)
            for field in fields
        ]
        ax.legend(handles=legend_handles, title="Knowledge fields", loc="upper right")

    no_dependencies = graph.number_of_nodes() - 1
    # A single field gets no legend, so it is reported in the title instead.
    field_info = f", field={fields[0]}" if len(fields) == 1 else ""
    # The axes cover the whole figure, so the title is drawn in the reserved top margin instead of an axes title.
    ax.text(
        fig_width / 2,
        fig_height - margin_top_in / 2,
        f"'{root.name}' DAG (lvl={no_levels}, dependencies={no_dependencies}{field_info})",
        fontsize=12,
        ha="center",
        va="center",
    )
    ax.set_xticks([])
    ax.set_yticks([])
    ax.axis("off")
    plt.savefig(f"dag_definition_{root.name}.png")
    plt.show()

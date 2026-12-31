from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.graph.node import NODE
from definit_db.data.field.mathematics.definitions.tree.binary_tree import BINARY_TREE
from definit_db.data.field.mathematics.definitions.tree.child import CHILD
from definit_db.data.field.mathematics.definitions.tree.full_binary_tree import FULL_BINARY_TREE
from definit_db.data.field.mathematics.definitions.tree.leaf import LEAF
from definit_db.data.field.mathematics.definitions.tree.node_depth import NODE_DEPTH


class _PerfectBinaryTree(Definition):
    def _get_content(self) -> str:
        return f"""
A {BINARY_TREE.key.get_reference("binary tree")} in which every internal (non-{LEAF.key.get_reference("leaf")})
{NODE.key.get_reference("node")} has exactly two {CHILD.key.get_reference(phrase="children")} and all
{LEAF.key.get_reference("leaf")} {NODE.key.get_reference(phrase="nodes")} are at the same
{NODE_DEPTH.key.get_reference(phrase="depth")}.

Equivalently, a perfect binary tree is {FULL_BINARY_TREE.key.get_reference("full")} 
and all {LEAF.key.get_reference(phrase="leaves")} are at the same {NODE_DEPTH.key.get_reference(phrase="depth")}.

---

Take {NODE.key.get_reference("node")} "A" with {CHILD.key.get_reference("children")} "B" and "C", where "B" has
{CHILD.key.get_reference(phrase="children")} "D" and "E" and "C" has {CHILD.key.get_reference(phrase="children")} "F"
and "G". Every internal {NODE.key.get_reference(phrase="node")} has exactly two
{CHILD.key.get_reference(phrase="children")}, and the {LEAF.key.get_reference("leaves")} "D", "E", "F", "G" all sit at
the same {NODE_DEPTH.key.get_reference(phrase="depth")}, so this {FULL_BINARY_TREE.key.get_reference("full")}
{BINARY_TREE.key.get_reference(phrase="binary tree")} is also perfect.
"""


PERFECT_BINARY_TREE = _PerfectBinaryTree(
    key=DefinitionKey(
        name="perfect binary tree",
        field=FieldName.MATHEMATICS,
    )
)

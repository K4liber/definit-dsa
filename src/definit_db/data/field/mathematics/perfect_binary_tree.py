from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.binary_tree import BINARY_TREE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.full_binary_tree import FULL_BINARY_TREE
from definit_db.data.field.mathematics.leaf import LEAF
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.node_depth import NODE_DEPTH
from definit_db.data.field.mathematics.tree import TREE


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

:::question
A {FULL_BINARY_TREE.key.get_reference(phrase="full binary tree")} is perfect when which additional {CONDITION.key.get_reference(phrase="condition")} holds?
- A) When every internal {NODE.key.get_reference(phrase="node")} has one {CHILD.key.get_reference(phrase="child")}
- B) When all {LEAF.key.get_reference(phrase="leaves")} are at the same {NODE_DEPTH.key.get_reference(phrase="depth")}
- C) When the {TREE.key.get_reference(phrase="tree")} has no {LEAF.key.get_reference(phrase="leaves")}
- D) When every {NODE.key.get_reference(phrase="node")} has at most two {CHILD.key.get_reference(phrase="children")}
Correct: B
:::
"""


PERFECT_BINARY_TREE = _PerfectBinaryTree(
    key=DefinitionKey(
        name="perfect binary tree",
        field=FieldName.MATHEMATICS,
    )
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.binary_tree import BINARY_TREE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.leaf import LEAF
from definit_db.data.field.mathematics.node import NODE


class _FullBinaryTree(Definition):
    def _get_content(self) -> str:
        return f"""
A {BINARY_TREE.key.get_reference("binary tree")} 
in which every {NODE.key.get_reference("node")} has either 0 or 2 {CHILD.key.get_reference(phrase="children")}.

Equivalently, every internal (non-{LEAF.key.get_reference("leaf")}) {NODE.key.get_reference(phrase="node")} has exactly
two {CHILD.key.get_reference(phrase="children")}.

---

Build a {BINARY_TREE.key.get_reference("binary tree")} where {NODE.key.get_reference("node")} "A" has
{CHILD.key.get_reference(phrase="children")} "B" and "C", and "B" has {CHILD.key.get_reference(phrase="children")} "D"
and "E". The {NODE.key.get_reference("nodes")} "C", "D", and "E" have no {CHILD.key.get_reference(phrase="children")},
so they are {LEAF.key.get_reference("leaves")}. Every {NODE.key.get_reference(phrase="node")} holds either 0 or 2
{CHILD.key.get_reference(phrase="children")}, so this is a full binary tree.

:::question
In this example, what makes this a full {BINARY_TREE.key.get_reference(phrase="binary tree")}?
- A) When every {NODE.key.get_reference(phrase="node")} has exactly two {CHILD.key.get_reference(phrase="children")}
- B) When all {NODE.key.get_reference(phrase="nodes")} have at most one {CHILD.key.get_reference(phrase="child")}
- C) When every {NODE.key.get_reference(phrase="node")} has either 0 or 2 {CHILD.key.get_reference(phrase="children")}
- D) When every {NODE.key.get_reference(phrase="node")} has at most two {CHILD.key.get_reference(phrase="children")}
Correct: C
:::
"""


FULL_BINARY_TREE = _FullBinaryTree(
    key=DefinitionKey(
        name="full binary tree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("proper binary tree", "strict binary tree"),
)

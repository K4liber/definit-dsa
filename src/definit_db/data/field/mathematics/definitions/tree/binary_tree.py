from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.graph.node import NODE
from definit_db.data.field.mathematics.definitions.tree.child import CHILD
from definit_db.data.field.mathematics.definitions.tree.n_ary_tree import N_ARY_TREE
from definit_db.data.field.mathematics.definitions.tree.tree import TREE


class _BinaryTree(Definition):
    plain_mentions = (
        "referred",
        "special case",
    )

    def _get_content(self) -> str:
        return f"""
A {TREE.key.get_reference(phrase="tree")} in which each {NODE.key.get_reference(phrase="node")} has at most two
{CHILD.key.get_reference(phrase="children")}, referred to as the left {CHILD.key.get_reference(phrase="child")} and the
right {CHILD.key.get_reference(phrase="child")}.

A binary tree is a special case of an {N_ARY_TREE.key.get_reference(phrase="n-ary tree")} where n = 2.

---

Arrange {NODE.key.get_reference(phrase="nodes")} as a {TREE.key.get_reference(phrase="tree")}: "A" has left
{CHILD.key.get_reference(phrase="child")} "B" and right {CHILD.key.get_reference(phrase="child")} "C", and "B" has a
left {CHILD.key.get_reference(phrase="child")} "D" but no right {CHILD.key.get_reference(phrase="child")}. Since no
{NODE.key.get_reference(phrase="node")} holds more than two {CHILD.key.get_reference(phrase="children")}, this is a
binary tree.
"""


BINARY_TREE = _BinaryTree(
    key=DefinitionKey(
        name="binary_tree",
        field=FieldName.MATHEMATICS,
    )
)

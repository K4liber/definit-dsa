from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.binary_tree import BINARY_TREE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.node import NODE


class _CompleteBinaryTree(Definition):
    def _get_content(self) -> str:
        return f"""
A {BINARY_TREE.key.get_reference(phrase="binary tree")} in which every level, except possibly the last, is completely
filled, and all {NODE.key.get_reference(phrase="nodes")} are as far left as possible. In a complete binary tree, all
{NODE.key.get_reference(phrase="nodes")} at the last level are filled from left to right. It can have between 1 and 2^h
{NODE.key.get_reference(phrase="nodes")} at
the last level h.

---

Take a {BINARY_TREE.key.get_reference(phrase="binary tree")} where {NODE.key.get_reference(phrase="node")} "A" has
{CHILD.key.get_reference(phrase="children")} "B" and "C", "B" has {CHILD.key.get_reference(phrase="children")} "D" and
"E", and "C" has a single {CHILD.key.get_reference(phrase="child")} "F". The first two levels are completely filled, and
the last level is filled left to right ("D", "E", "F") with no gap before "F". Because every
{NODE.key.get_reference(phrase="node")} sits as far left as possible, this is a complete
binary tree.

:::question
In this example, what makes this {BINARY_TREE.key.get_reference(phrase="binary tree")} complete?
- A) Every level, except possibly the last, is completely filled, and all {NODE.key.get_reference(phrase="nodes")} are as far left as possible: at the last level the {NODE.key.get_reference(phrase="nodes")} are filled from left to right
- B) Every {NODE.key.get_reference(phrase="node")} has exactly two {CHILD.key.get_reference(phrase="children")}
- C) All {NODE.key.get_reference(phrase="nodes")} sit at the last level
- D) It has no {NODE.key.get_reference(phrase="nodes")}
Correct: A
:::
"""


COMPLETE_BINARY_TREE = _CompleteBinaryTree(
    key=DefinitionKey(
        name="complete_binary_tree",
        field=FieldName.MATHEMATICS,
    )
)

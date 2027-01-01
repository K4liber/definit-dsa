from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.parent import PARENT
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.tree import TREE


class _HeapTree(Definition):
    plain_mentions = ("type",)

    def _get_content(self) -> str:
        return f"""
A type of {TREE.key.get_reference(phrase="tree")} {DATA_STRUCTURE.key.get_reference(phrase="data structure")} that
satisfies the heap property: the value of each
{NODE.key.get_reference(phrase="node")} is greater than or equal to (or less than or equal to) the values of its
{CHILD.key.get_reference(phrase="children")}. This property allows for
{EFFICIENCY.key.get_reference(phrase="efficient")} retrieval of the minimum (or maximum)
{ITEM.key.get_reference(phrase="element")} in the {TREE.key.get_reference(phrase="tree")}.

---

Arrange {NODE.key.get_reference(phrase="nodes")} in a {TREE.key.get_reference(phrase="tree")} so the
{ROOT.key.get_reference(phrase="root")} holds "9" with {CHILD.key.get_reference(phrase="children")} "5" and "4", and "5"
has a {CHILD.key.get_reference(phrase="child")} "2". Every {PARENT.key.get_reference(phrase="parent")}'s value is
greater than or equal to its {CHILD.key.get_reference(phrase="children")}'s ("9" ≥ "5" and "4"; "5" ≥ "2"), so the heap
property holds and the maximum {ITEM.key.get_reference(phrase="element")} "9" sits at the
{ROOT.key.get_reference(phrase="root")}, ready to be read in a single step.

:::question
Which {ROOT.key.get_reference(phrase="root")} and {CHILD.key.get_reference(phrase="children")} satisfy the heap property?
- A) {ROOT.key.get_reference(phrase="Root")} 9 with {CHILD.key.get_reference(phrase="children")} 5 and 4
- B) {ROOT.key.get_reference(phrase="Root")} 3 with {CHILD.key.get_reference(phrase="children")} 5 and 1
- C) {ROOT.key.get_reference(phrase="Root")} 2 with {CHILD.key.get_reference(phrase="children")} 4 and 3
- D) {ROOT.key.get_reference(phrase="Root")} 1 with {CHILD.key.get_reference(phrase="children")} 2 and 3
Correct: A
:::
"""


HEAP_TREE = _HeapTree(
    key=DefinitionKey(
        name="heap_tree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("heap",),
)

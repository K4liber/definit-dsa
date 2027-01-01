from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.parent import PARENT
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.tree import TREE


class _Ancestor(Definition):
    forms = ("ancestors",)

    def _get_content(self) -> str:
        return f"""
In a {TREE.key.get_reference(phrase="tree")}, an ancestor of a {NODE.key.get_reference(phrase="node")} is any
{NODE.key.get_reference(phrase="node")} on the {PATH.key.get_reference(phrase="path")} from the
{ROOT.key.get_reference(phrase="root")} to that {NODE.key.get_reference(phrase="node")}. Depending on convention, the
{NODE.key.get_reference(phrase="node")} itself may also be considered its own ancestor.

---

In a {TREE.key.get_reference(phrase="tree")} where {ROOT.key.get_reference(phrase="root")} "A" is the
{PARENT.key.get_reference(phrase="parent")} of "B", and "B" is the {PARENT.key.get_reference(phrase="parent")} of "D",
the ancestors of {NODE.key.get_reference(phrase="node")} "D" are "B" and "A", since both lie on the
{PATH.key.get_reference(phrase="path")} from the {ROOT.key.get_reference(phrase="root")} to "D".

:::question
In a {TREE.key.get_reference(phrase="tree")} where {ROOT.key.get_reference(phrase="root")} W is the {PARENT.key.get_reference(phrase="parent")} of X, X is the {PARENT.key.get_reference(phrase="parent")} of Y, and Y is the {PARENT.key.get_reference(phrase="parent")} of Z, which {NODE.key.get_reference(phrase="nodes")} are ancestors of Z, following the example's convention?
- A) W, X, and Y
- B) X and Y
- C) Y only
- D) Z only
Correct: A
:::
"""


ANCESTOR = _Ancestor(
    key=DefinitionKey(
        name="ancestor",
        field=FieldName.MATHEMATICS,
    )
)

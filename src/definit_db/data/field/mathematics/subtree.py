from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.descendant import DESCENDANT
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.parent import PARENT
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.tree import TREE


class _Subtree(Definition):
    forms = ("subtrees",)

    def _get_content(self) -> str:
        return f"""
A {TREE.key.get_reference(phrase="tree")} formed from a {NODE.key.get_reference(phrase="node")} and all its 
{DESCENDANT.key.get_reference(phrase="descendants")} in a {TREE.key.get_reference(phrase="tree")}.

---

In a {TREE.key.get_reference(phrase="tree")} where "A" is the {PARENT.key.get_reference(phrase="parent")} of "B" and
"C", and "B" is the {PARENT.key.get_reference(phrase="parent")} of "D" and "E", the subtree {ROOT.key.get_reference(phrase="rooted")} at
{NODE.key.get_reference(phrase="node")} "B" consists of "B" together with its
{DESCENDANT.key.get_reference(phrase="descendants")} "D" and "E".

:::question
In a {TREE.key.get_reference(phrase="tree")} where W is the {PARENT.key.get_reference(phrase="parent")} of X and Y, and X is the {PARENT.key.get_reference(phrase="parent")} of Z, which {NODE.key.get_reference(phrase="nodes")} form the subtree {ROOT.key.get_reference(phrase="rooted")} at X?
- A) W, X, and Y
- B) X and Z
- C) X, Y, and Z
- D) Z only
Correct: B
:::
"""


SUBTREE = _Subtree(
    key=DefinitionKey(
        name="subtree",
        field=FieldName.MATHEMATICS,
    )
)

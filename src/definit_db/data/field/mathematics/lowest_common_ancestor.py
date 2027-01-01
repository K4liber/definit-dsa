from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.ancestor import ANCESTOR
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.parent import PARENT
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.tree import TREE


class _LowestCommonAncestor(Definition):
    def _get_content(self) -> str:
        return f"""
The lowest common ancestor of two {NODE.key.get_reference(phrase="nodes")} in a {TREE.key.get_reference(phrase="tree")}
is the deepest {NODE.key.get_reference(phrase="node")} that is an {ANCESTOR.key.get_reference(phrase="ancestor")} of
both {NODE.key.get_reference(phrase="nodes")}. Equivalently, it is the common
{ANCESTOR.key.get_reference(phrase="ancestor")} farthest from the {ROOT.key.get_reference(phrase="root")} and
closest to the two given
{NODE.key.get_reference(phrase="nodes")}.

---

In a {TREE.key.get_reference(phrase="tree")} where "A" is the {PARENT.key.get_reference(phrase="parent")} of "B" and
"C", and "B" is the {PARENT.key.get_reference(phrase="parent")} of "D" and "E", the lowest common
{ANCESTOR.key.get_reference(phrase="ancestor")} of {NODE.key.get_reference(phrase="nodes")} "D" and "E" is "B", while
the lowest common ancestor of "D" and "C" is "A".

:::question
In a {TREE.key.get_reference(phrase="tree")} where W is the {PARENT.key.get_reference(phrase="parent")} of X and Y, X is the {PARENT.key.get_reference(phrase="parent")} of Z, and Y is the {PARENT.key.get_reference(phrase="parent")} of V, what is the lowest common {ANCESTOR.key.get_reference(phrase="ancestor")} of Z and V?
- A) W
- B) X
- C) Y
- D) Z
Correct: A
:::
"""


LOWEST_COMMON_ANCESTOR = _LowestCommonAncestor(
    key=DefinitionKey(
        name="lowest common ancestor",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["LCA"],
)

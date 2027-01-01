from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.leaf import LEAF
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.tree import TREE


class _TreeHeight(Definition):
    forms = ("height", "heights")

    def _get_content(self) -> str:
        return f"""
The height of a {ROOT.key.get_reference(phrase="rooted")} {TREE.key.get_reference(phrase="tree")} is the largest number of
{EDGE.key.get_reference(phrase="edges")} on a {PATH.key.get_reference(phrase="path")} from the
{ROOT.key.get_reference(phrase="root")} to a {LEAF.key.get_reference(phrase="leaf")}.

---

A {TREE.key.get_reference(phrase="tree")} with just a {ROOT.key.get_reference(phrase="root")} has height 0. If
its longest {PATH.key.get_reference(phrase="path")} from the {ROOT.key.get_reference(phrase="root")} to a
{LEAF.key.get_reference(phrase="leaf")} is `A → B → C`, its height is 2.

:::question
In this example, what is the {TREE.key.get_reference(phrase="tree")}'s height?
- A) 1
- B) 3
- C) 0
- D) 2: the largest number of {EDGE.key.get_reference(phrase="edges")} on a {PATH.key.get_reference(phrase="path")} from the {ROOT.key.get_reference(phrase="root")} to a {LEAF.key.get_reference(phrase="leaf")}
Correct: D
:::
"""


TREE_HEIGHT = _TreeHeight(
    key=DefinitionKey(name="tree height", field=FieldName.MATHEMATICS),
)

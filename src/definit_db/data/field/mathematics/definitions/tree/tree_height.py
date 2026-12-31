from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.graph.edge import EDGE
from definit_db.data.field.mathematics.definitions.graph.path import PATH
from definit_db.data.field.mathematics.definitions.tree.leaf import LEAF
from definit_db.data.field.mathematics.definitions.tree.root import ROOT
from definit_db.data.field.mathematics.definitions.tree.tree import TREE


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
"""


TREE_HEIGHT = _TreeHeight(
    key=DefinitionKey(name="tree height", field=FieldName.MATHEMATICS),
)

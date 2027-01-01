from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.tree import TREE


class _NodeDepth(Definition):
    forms = ("depth", "depths")

    def _get_content(self) -> str:
        return f"""
The depth of a {NODE.key.get_reference(phrase="node")} in a {ROOT.key.get_reference(phrase="rooted")} {TREE.key.get_reference(phrase="tree")} is the
number of {EDGE.key.get_reference(phrase="edges")} on the {PATH.key.get_reference(phrase="path")} from the
{ROOT.key.get_reference(phrase="root")} to that {NODE.key.get_reference(phrase="node")}.

---

On the {PATH.key.get_reference(phrase="path")} `A → B → C` starting at the
{ROOT.key.get_reference(phrase="root")} A, the depths of A, B and C are 0, 1 and 2.

:::question
In this example, what is the depth of {NODE.key.get_reference(phrase="node")} C?
- A) 0
- B) 2: the number of {EDGE.key.get_reference(phrase="edges")} on the {PATH.key.get_reference(phrase="path")} from the {ROOT.key.get_reference(phrase="root")} to C
- C) 1
- D) 3
Correct: B
:::
"""


NODE_DEPTH = _NodeDepth(
    key=DefinitionKey(name="node depth", field=FieldName.MATHEMATICS),
)

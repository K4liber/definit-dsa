from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.parent import PARENT
from definit_db.data.field.mathematics.tree import TREE
from definit_db.data.field.mathematics.uniqueness import UNIQUENESS


class _Root(Definition):
    forms = (
        "roots",
        "rooted",
    )

    def _get_content(self) -> str:
        return f"""
The root of a {TREE.key.get_reference("tree")} is the {UNIQUENESS.key.get_reference(phrase="unique")} 
{NODE.key.get_reference("node")} with no {PARENT.key.get_reference(phrase="parent")}.

---

In a {TREE.key.get_reference("tree")} where {NODE.key.get_reference("node")} "A" is the
{PARENT.key.get_reference(phrase="parent")} of "B" and "C", and "B"
is the {PARENT.key.get_reference(phrase="parent")} of "D", only "A" has no
{PARENT.key.get_reference(phrase="parent")}. "A" is therefore the root of the {TREE.key.get_reference(phrase="tree")}.

:::question
In this example, which {NODE.key.get_reference(phrase="node")} is the root?
- A) "D"
- B) "B" and "C"
- C) "A": the {UNIQUENESS.key.get_reference(phrase="unique")} {NODE.key.get_reference(phrase="node")} with no {PARENT.key.get_reference(phrase="parent")}
- D) Every {NODE.key.get_reference(phrase="node")} is a root
Correct: C
:::
"""


ROOT = _Root(
    key=DefinitionKey(
        name="root",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["root node"],
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.descendant import DESCENDANT
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.tree import TREE


class _Leaf(Definition):
    forms = ("leaves",)

    plain_mentions = ("branches",)

    def _get_content(self) -> str:
        return f"""
A {NODE.key.get_reference(phrase="node")} in a {TREE.key.get_reference(phrase="tree")} that does not have 
any {CHILD.key.get_reference(phrase="children")} ({DESCENDANT.key.get_reference(phrase="descendants")}).

---

Picture a small {TREE.key.get_reference(phrase="tree")} where {NODE.key.get_reference(phrase="node")} "A" branches to
"B" and "C". Since "B" and "C" have no {CHILD.key.get_reference(phrase="children")} of their own, each of them is a
leaf, while "A"
is not.

:::question
In this example, which {NODE.key.get_reference(phrase="nodes")} are leaves?
- A) "A" only
- B) "B" and "C": the {NODE.key.get_reference(phrase="nodes")} that do not have any {CHILD.key.get_reference(phrase="children")}
- C) All three {NODE.key.get_reference(phrase="nodes")}
- D) No {NODE.key.get_reference(phrase="node")}
Correct: B
:::
"""


LEAF = _Leaf(
    key=DefinitionKey(
        name="leaf",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["leaf node", "terminal node"],
)

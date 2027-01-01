from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.tree import TREE


class _NAryTree(Definition):
    plain_mentions = ("limit",)

    def _get_content(self) -> str:
        return f"""
A {TREE.key.get_reference("tree")} in which each 
{NODE.key.get_reference("node")} has no more than n {CHILD.key.get_reference("children")}.

---

Fix n = 3 and build a {TREE.key.get_reference("tree")} where no {NODE.key.get_reference("node")} may have more than
three {CHILD.key.get_reference(phrase="children")}: "A" has {CHILD.key.get_reference(phrase="children")} "B", "C", "D",
and "B" has a single {CHILD.key.get_reference(phrase="child")} "E". Every {NODE.key.get_reference(phrase="node")} stays
within the limit of three {CHILD.key.get_reference(phrase="children")}, so this is an n-ary tree with n = 3.

:::question
In this example, what is the maximum number of {CHILD.key.get_reference(phrase="children")} that a {NODE.key.get_reference(phrase="node")} can have?
- A) 2
- B) Any number of {CHILD.key.get_reference(phrase="children")}
- C) 3
- D) 1
Correct: C
:::
"""


N_ARY_TREE = _NAryTree(
    key=DefinitionKey(
        name="n-ary tree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["n-way tree"],
)

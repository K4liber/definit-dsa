from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.symbol import SYMBOL


class _Node(Definition):
    forms = ("nodes",)

    plain_mentions = ("context",)

    def _get_content(self) -> str:
        return f"""
A node is an abstract entity that can represent an {OBJECT.key.get_reference(phrase="object")}
or position in a structure. It does not imply any connections or context on its own.

---

Consider three cities {LABEL.key.get_reference(phrase="labeled")} "A", "B", and "C". Each city is an {OBJECT.key.get_reference(phrase="object")} 
that we place in a structure as a node.

:::question
A city is represented as an abstract entity in a structure, with roads as connections. Which option best classifies the city?
- A) A connection between two cities
- B) A {LABEL.key.get_reference(phrase="label")} of the structure
- C) A {SYMBOL.key.get_reference(phrase="symbol")} for a road
- D) A node: an abstract entity that can represent an {OBJECT.key.get_reference(phrase="object")} or position in a structure
Correct: D
:::
"""


NODE = _Node(
    key=DefinitionKey(
        name="node",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["vertex"],
)

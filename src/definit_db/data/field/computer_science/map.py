from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.key import KEY
from definit_db.data.field.mathematics.domain import DOMAIN
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.set import SET


class _Map(Definition):
    forms = (
        "maps",
        "mapped",
    )

    plain_mentions = ("models",)

    def _get_content(self) -> str:
        return f"""
A {DATA_STRUCTURE.key.get_reference(phrase="data structure")} that associates each
{KEY.key.get_reference(phrase="key")}
{ITEM.key.get_reference(phrase="item")} with at most one value {ITEM.key.get_reference(phrase="item")}. It models the
mathematical {FUNCTION.key.get_reference(phrase="function")} abstraction, where the
{SET.key.get_reference(phrase="set")} of {KEY.key.get_reference(phrase="keys")} forms the
{FUNCTION.key.get_reference(phrase="function")}'s {DOMAIN.key.get_reference(phrase="domain")} and
each {KEY.key.get_reference(phrase="key")} maps to exactly one value.

---

For example, a map from student names to exam scores might contain the pairs ("Alice", 92), ("Bob", 85), and 
("Carol", 78). Looking up the {KEY.key.get_reference(phrase="key")} "Alice" returns the value 92; looking up a
{KEY.key.get_reference(phrase="key")} that is not present (such as "Dan") 
returns nothing. Assigning "Alice" a second time replaces 92 with the new value, which is what keeps the "at most one 
value per {KEY.key.get_reference(phrase="key")}" rule intact.

:::question
A map contains ("Alice", 92) and ("Bob", 85). After assigning "Bob" the value 90, what does looking up the {KEY.key.get_reference(phrase="key")} "Bob" return?
- A) 85
- B) 90
- C) 92
- D) Nothing
Correct: B
:::
"""


MAP = _Map(
    key=DefinitionKey(
        name="map",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["mapping"],
)

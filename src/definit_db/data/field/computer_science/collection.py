from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.collection import COLLECTION as MATH_COLLECTION
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER


class _Collection(Definition):
    forms = ("collections",)

    def _get_content(self) -> str:
        return f"""
A collection represents a mathematical {MATH_COLLECTION.key.get_reference()} of
{ITEM.key.get_reference("items")} and provides ways to work with them, such as asking how many
it holds or whether it contains a particular {ITEM.key.get_reference()}. A collection can be empty.

---

Add 3, 1, and 3 to an empty collection. If it keeps the {ORDER.key.get_reference()} in which
{ITEM.key.get_reference("items")} were added and allows duplicates, it holds 3, 1, 3.
If it does not allow duplicates, it holds only two {ITEM.key.get_reference("items")}: 3 and 1.

:::question
Add 2, 4, 2, and 5 to an empty collection that keeps {ORDER.key.get_reference(phrase="order")} and allows duplicates. What does it hold?
- A) 2, 4, 5
- B) 2, 4, 2, 5
- C) 4, 2, 2, 5
- D) 5, 2, 4, 2
Correct: B
:::
"""


COLLECTION = _Collection(
    key=DefinitionKey(
        name="collection",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("container",),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.collection import COLLECTION
from definit_db.data.field.computer_science.data_type import DATA_TYPE
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _List(Definition):
    forms = (
        "lists",
        "sequences",
        "listed",
    )

    plain_mentions = ("leaves",)

    def _get_content(self) -> str:
        return f"""
An {ORDER.key.get_reference(phrase="ordered")} {COLLECTION.key.get_reference(phrase="collection")}.
Its {ITEM.key.get_reference(phrase="elements")} form a {SEQUENCE.key.get_reference(phrase="sequence")}.
One can add, remove, and pop any
{ITEM.key.get_reference(phrase="element")} from the list. A list can {STORAGE.key.get_reference(phrase="store")}
{ITEM.key.get_reference(phrase="elements")} of different {DATA_TYPE.key.get_reference(phrase="types")}.

---

For example, a list holding the exam scores [72, 85, 90] keeps them in that exact
{ORDER.key.get_reference(phrase="order")}. Adding 91 to the end
produces [72, 85, 90, 91], removing 85 leaves [72, 90, 91], and popping the last
{ITEM.key.get_reference(phrase="element")} returns 91 and leaves [72, 90]. Because
{ORDER.key.get_reference(phrase="order")} matters, [72, 85, 90] is a
different list from [90, 85, 72].

:::question
A list holds [4, 8, 15]. After adding 16 to the end and removing 8, what does the list contain?
- A) [4, 8, 15, 16]
- B) [4, 15, 16]
- C) [4, 8, 16]
- D) [8, 15, 16]
Correct: B
:::
"""


LIST = _List(
    key=DefinitionKey(
        name="list",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["sequence"],
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.item import ITEM


class _Table(Definition):
    forms = ("tables",)

    plain_mentions = ("reference",)

    def _get_content(self) -> str:
        return f"""
A table is a structured {COLLECTION.key.get_reference(phrase="collection")} of {ITEM.key.get_reference(phrase="items")}
arranged so that each entry can be looked up by its position or by an associated 
{INDEX.key.get_reference(phrase="index")}. A one-dimensional table {STORAGE.key.get_reference(phrase="stores")} entries in a single row or column, 
while a two-dimensional table arranges them into rows and columns. 
Tables are used to organize values for quick reference.

---

A one-dimensional table of city populations might {STORAGE.key.get_reference(phrase="store")}
(3, 1, 8) for cities A, B, and C, letting each value be retrieved by its {INDEX.key.get_reference(phrase="index")}.

:::question
In this example, how can each entry be retrieved?
- A) Only by guessing it
- B) By its color
- C) It cannot be retrieved
- D) By its {INDEX.key.get_reference(phrase="index")}
Correct: D
:::
"""


TABLE = _Table(
    key=DefinitionKey(
        name="table",
        field=FieldName.MATHEMATICS,
    )
)

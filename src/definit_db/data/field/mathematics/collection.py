from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT


class _Collection(Definition):
    forms = ("collections",)

    def _get_content(self) -> str:
        return f"""
A collection is a group of {OBJECT.key.get_reference(phrase="objects")} considered together.

---

The books placed on a single shelf form a collection of {OBJECT.key.get_reference(phrase="objects")}
considered together. Adding a new book or removing one changes the collection.

:::question
A shelf holds 4 books, and 2 more books are added. How many {OBJECT.key.get_reference(phrase="objects")} are on the shelf?
- A) 2
- B) 4
- C) 6
- D) 8
Correct: C
:::
"""


COLLECTION = _Collection(
    key=DefinitionKey(
        name="collection",
        field=FieldName.MATHEMATICS,
    )
)

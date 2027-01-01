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
In this example, what is the group of {OBJECT.key.get_reference(phrase="objects")} on the shelf?
- A) A single {OBJECT.key.get_reference(phrase="object")}
- B) An action performed on {OBJECT.key.get_reference(phrase="objects")}
- C) A shelf
- D) A collection
Correct: D
:::
"""


COLLECTION = _Collection(
    key=DefinitionKey(
        name="collection",
        field=FieldName.MATHEMATICS,
    )
)

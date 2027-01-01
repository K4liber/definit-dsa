from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.object import OBJECT
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.item import ITEM


class _ShallowCopy(Definition):
    forms = ("shallow copies",)

    def _get_content(self) -> str:
        return f"""
A shallow copy creates a new top-level {COLLECTION.key.get_reference(phrase="collection")} but keeps the same
{OBJECT.key.get_reference(phrase="objects")} inside it.

---

Two {LIST.key.get_reference(phrase="lists")} share a nested {LIST.key.get_reference(phrase="list")} after a
shallow copy. Adding an {ITEM.key.get_reference(phrase="item")} to the nested
{LIST.key.get_reference(phrase="list")} is visible through both copies. Adding one to the top-level copy does not
change the original.

:::question
In this example, what happens when an {ITEM.key.get_reference(phrase="item")} is added to the nested {LIST.key.get_reference(phrase="list")}?
- A) Only the copy changes
- B) Only the original changes
- C) Nothing changes
- D) The change is visible through both copies, because a shallow copy creates a new top-level {COLLECTION.key.get_reference(phrase="collection")} but keeps the same {OBJECT.key.get_reference(phrase="objects")} inside
Correct: D
:::
"""


SHALLOW_COPY = _ShallowCopy(
    key=DefinitionKey(name="shallow copy", field=FieldName.COMPUTER_SCIENCE),
)

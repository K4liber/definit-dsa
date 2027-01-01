from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.object import OBJECT


class _Item(Definition):
    forms = ("elements", "items")

    def _get_content(self) -> str:
        return f"""
A single {OBJECT.key.get_reference("object")} considered as one of the members of a
{COLLECTION.key.get_reference("collection")}.

---

In the {COLLECTION.key.get_reference(phrase="collection")} (1, 2, 3), the
number "2" is an item:
it is a single {OBJECT.key.get_reference("object")} that belongs to the
{COLLECTION.key.get_reference("collection")}.

:::question
In this example, what is the number 2 in the {COLLECTION.key.get_reference(phrase="collection")} (1, 2, 3)?
- A) The whole {COLLECTION.key.get_reference(phrase="collection")}
- B) An item: a single {OBJECT.key.get_reference(phrase="object")} considered as one of the members of the {COLLECTION.key.get_reference(phrase="collection")}
- C) A group of {OBJECT.key.get_reference(phrase="objects")} considered together
- D) Something outside the {COLLECTION.key.get_reference(phrase="collection")}
Correct: B
:::
"""


ITEM = _Item(
    key=DefinitionKey(
        name="item",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["element"],
)

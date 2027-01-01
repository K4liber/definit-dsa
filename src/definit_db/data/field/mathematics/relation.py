from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.object import OBJECT


class _Relation(Definition):
    forms = ("relations", "relationships")

    def _get_content(self) -> str:
        return f"""
A relation describes a connection or association between
{ITEM.key.get_reference(phrase="elements")} of a {COLLECTION.key.get_reference("collection")}.

---

"is less than" is a relation. Applying it to the {COLLECTION.key.get_reference(phrase="collection")} 
(1, 2, 3) it connects 1 to 2, 1 to 3, and 2 to 3.

:::question
In this example, what is "is less than"?
- A) An {OBJECT.key.get_reference(phrase="object")} of the {COLLECTION.key.get_reference(phrase="collection")}
- B) A single {ITEM.key.get_reference(phrase="item")} of the {COLLECTION.key.get_reference(phrase="collection")}
- C) A relation: a connection or association between {ITEM.key.get_reference(phrase="elements")} of a {COLLECTION.key.get_reference(phrase="collection")}
- D) A group of {OBJECT.key.get_reference(phrase="objects")} considered together
Correct: C
:::
"""


RELATION = _Relation(
    key=DefinitionKey(
        name="relation",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["relationship"],
)

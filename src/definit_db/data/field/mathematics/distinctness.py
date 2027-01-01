from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.relation import RELATION
from definit_db.data.field.mathematics.uniqueness import UNIQUENESS


class _Distinctness(Definition):
    forms = ("distinct",)

    def _get_content(self) -> str:
        return f"""
Distinctness is the property that no two {OBJECT.key.get_reference("objects")} in a given
{COLLECTION.key.get_reference(phrase="collection")} are equal to one another: each
{OBJECT.key.get_reference(phrase="object")} occurs at most once. Whereas
{UNIQUENESS.key.get_reference(phrase="uniqueness")} concerns a single {OBJECT.key.get_reference(phrase="object")}
satisfying a {CONDITION.key.get_reference(phrase="condition")}, distinctness is a pairwise
{RELATION.key.get_reference()} between the members of a group.

---

In the {COLLECTION.key.get_reference(phrase="collection")} {{"a", "b", "c"}}, all three
{ITEM.key.get_reference(phrase="elements")} are distinct: no two are equal. In the
{COLLECTION.key.get_reference(phrase="collection")} {{"a", "a", "b"}}, the two copies of "a" are not distinct from each
other, so the {COLLECTION.key.get_reference(phrase="collection")} does not have distinct
{ITEM.key.get_reference(phrase="elements")}. The {ITEM.key.get_reference(phrase="elements")} "a" and "A" are distinct
(they differ), while "a"
and "a" are not (they are equal).

:::question
In this example, why does the {COLLECTION.key.get_reference(phrase="collection")} {{"a", "a", "b"}} not have distinct {ITEM.key.get_reference(phrase="elements")}?
- A) Because the two copies of "a" are equal, and distinctness requires that no two {OBJECT.key.get_reference(phrase="objects")} in a {COLLECTION.key.get_reference(phrase="collection")} are equal to one another
- B) Because it has three {ITEM.key.get_reference(phrase="elements")}
- C) Because "a" and "b" differ
- D) Because it has no {ORDER.key.get_reference(phrase="order")}
Correct: A
:::
"""


DISTINCTNESS = _Distinctness(
    key=DefinitionKey(
        name="distinctness",
        field=FieldName.MATHEMATICS,
    )
)

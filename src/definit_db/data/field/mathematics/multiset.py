from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.set import SET


class _Multiset(Definition):
    forms = ("multisets",)

    def _get_content(self) -> str:
        return f"""
A multiset is a {COLLECTION.key.get_reference(phrase="collection")}, similar to a {SET.key.get_reference(phrase="set")},
that allows the same {ITEM.key.get_reference(phrase="element")} to occur more than once. Unlike a
{SET.key.get_reference(phrase="set")}, which only contains {DISTINCTNESS.key.get_reference(phrase="distinct")}
{ITEM.key.get_reference(phrase="elements")}, a multiset also records how many times each
{ITEM.key.get_reference(phrase="element")} appears.

---

The multiset (1, 1, 2, 3, 3, 3) contains 1 twice, 2 once, and 3 three times.
As a {SET.key.get_reference(phrase="set")} it would collapse to (1, 2, 3), but as a multiset the repeated
{ITEM.key.get_reference(phrase="elements")} are kept.

:::question
A {COLLECTION.key.get_reference(phrase="collection")} keeps two copies of 1 and three copies of 3 instead of keeping just one copy of each value. Which option best classifies it?
- A) A multiset is a {COLLECTION.key.get_reference(phrase="collection")} that allows the same {ITEM.key.get_reference(phrase="element")} to occur more than once and records how many times each appears, while a {SET.key.get_reference(phrase="set")} contains only {DISTINCTNESS.key.get_reference(phrase="distinct")} {ITEM.key.get_reference(phrase="elements")}
- B) A multiset can never contain repeated {ITEM.key.get_reference(phrase="elements")}
- C) A multiset is always {ORDER.key.get_reference(phrase="ordered")}, while a {SET.key.get_reference(phrase="set")} is not
- D) There is no difference
Correct: A
:::
"""


MULTISET = _Multiset(
    key=DefinitionKey(
        name="multiset",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["bag"],
)

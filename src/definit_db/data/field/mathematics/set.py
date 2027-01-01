from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.order import ORDER


class _Set(Definition):
    forms = (
        "sets",
        "setting",
        "unset",
        "settings",
    )

    plain_mentions = ("called",)

    def _get_content(self) -> str:
        return f"""
A set is an {ORDER.key.get_reference(phrase="unordered")} {COLLECTION.key.get_reference(phrase="collection")} of
{DISTINCTNESS.key.get_reference(phrase="distinct")} things. These things are called
{ITEM.key.get_reference(phrase="elements")} or members of the
set and are typically mathematical {OBJECT.key.get_reference(phrase="objects")} of any kind.

---

(1, 2, 3) is a set containing three {OBJECT.key.get_reference(phrase="objects")}.
The {ORDER.key.get_reference(phrase="order")} does not matter — (3, 1, 2) is the same set.
However, (1, 1, 2, 3) is not valid because "1" appears twice; sets only contain different things.

:::question
In this example, why is (1, 1, 2, 3) not a valid set?
- A) Because a set must contain exactly four things
- B) Because the {ORDER.key.get_reference(phrase="order")} of things matters in a set
- C) Because numbers cannot be members of a set
- D) Because a set is an {ORDER.key.get_reference(phrase="unordered")} {COLLECTION.key.get_reference(phrase="collection")} of {DISTINCTNESS.key.get_reference(phrase="distinct")} things, and "1" appears twice
Correct: D
:::
"""


SET = _Set(
    key=DefinitionKey(
        name="set",
        field=FieldName.MATHEMATICS,
    )
)

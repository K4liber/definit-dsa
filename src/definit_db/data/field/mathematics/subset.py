from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.set import SET


class _Subset(Definition):
    forms = ("subsets",)

    def _get_content(self) -> str:
        return f"""
A {SET.key.get_reference(phrase="set")} all of whose {ITEM.key.get_reference(phrase="elements")} are contained in
another {SET.key.get_reference(phrase="set")}. If every {ITEM.key.get_reference(phrase="element")} of
{SET.key.get_reference(phrase="set")} A is also an {ITEM.key.get_reference(phrase="element")} of
{SET.key.get_reference(phrase="set")} B, then A is a subset of B.

---

The {SET.key.get_reference(phrase="set")} (1, 3) is a subset of (1, 2, 3, 4), since every
{ITEM.key.get_reference(phrase="element")} of (1, 3) also belongs to (1, 2, 3, 4). The
{SET.key.get_reference(phrase="set")} (1, 5) is not a subset of (1, 2, 3, 4), since 5 is not contained in it.

:::question
Is the {SET.key.get_reference(phrase="set")} (2, 6) a subset of (1, 2, 3, 4)?
- A) Yes, every {ITEM.key.get_reference(phrase="element")} belongs to both
- B) No, 6 is not contained in (1, 2, 3, 4)
- C) No, a subset must be empty
- D) Yes, because both {SET.key.get_reference(phrase="sets")} have the same size
Correct: B
:::
"""


SUBSET = _Subset(
    key=DefinitionKey(
        name="subset",
        field=FieldName.MATHEMATICS,
    )
)

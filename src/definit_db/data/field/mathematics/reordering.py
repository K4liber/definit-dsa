from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Reordering(Definition):
    forms = (
        "permutations",
        "rearranging",
        "reordered",
    )

    def _get_content(self) -> str:
        return f"""
A change in the {ORDER.key.get_reference(phrase="order")} of {ITEM.key.get_reference(phrase="items")} in a
{SEQUENCE.key.get_reference("sequence")}, without changing which {ITEM.key.get_reference(phrase="items")} are present.

---

The {SEQUENCE.key.get_reference("sequence")} [1, 2, 3] can be reordered to [3, 1, 2] or [2, 3, 1].
All three contain the same {ITEM.key.get_reference(phrase="items")} — only the {ORDER.key.get_reference(phrase="arrangement")} differs.

:::question
When `(1, 2, 3)` becomes `(2, 3, 1)`, the {ITEM.key.get_reference(phrase="items")} present stay the same. Which option describes what changed?
- A) Only the {ORDER.key.get_reference(phrase="order")} of the {ITEM.key.get_reference(phrase="items")}: which {ITEM.key.get_reference(phrase="items")} are present stays the same
- B) The {ITEM.key.get_reference(phrase="items")} themselves
- C) The number of {ITEM.key.get_reference(phrase="items")}
- D) Nothing at all
Correct: A
:::
"""


REORDERING = _Reordering(
    key=DefinitionKey(
        name="reordering",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["permutation", "rearrangement"],
)

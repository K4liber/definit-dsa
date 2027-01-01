from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.boundary import BOUNDARY
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.subsequence import SUBSEQUENCE
from definit_db.data.field.mathematics.translation import TRANSLATION


class _Window(Definition):
    forms = ("windows",)

    plain_mentions = ("right shifts", "unit")

    def _get_content(self) -> str:
        return f"""
A contiguous {SUBSEQUENCE.key.get_reference(phrase="subsequence")} of a {SEQUENCE.key.get_reference(phrase="sequence")}
being examined as a unit. A window is defined by its two {BOUNDARY.key.get_reference(phrase="boundaries")} — a start and
an end — and contains exactly the {ITEM.key.get_reference(phrase="items")} between them in their original
{ORDER.key.get_reference(phrase="order")}. The
{BOUNDARY.key.get_reference(phrase="boundaries")} may be moved to {TRANSLATION.key.get_reference(phrase="shift")} the window across the
{SEQUENCE.key.get_reference(phrase="sequence")}, changing which {ITEM.key.get_reference(phrase="items")} it covers
without
rebuilding it from scratch.

---

On the {SEQUENCE.key.get_reference(phrase="sequence")} [4, 2, 7, 1, 9], a window of size 3 starting at the left
covers [4, 2, 7]. Moving the start one step right and the end one step right shifts the window to cover [2, 7, 1],
then [7, 1, 9]. At each step the window drops its leftmost {ITEM.key.get_reference(phrase="item")} and picks up the next
{ITEM.key.get_reference(phrase="item")} on the right, so the contents are updated incrementally rather than re-examined
from the beginning.

:::question
In this example, which {ITEM.key.get_reference(phrase="items")} does the window of size 3 starting at the left cover?
- A) [2, 7, 1]
- B) [4, 2, 7]
- C) [7, 1, 9]
- D) [4, 2, 7, 1]
Correct: B
:::
"""


WINDOW = _Window(
    key=DefinitionKey(
        name="window",
        field=FieldName.MATHEMATICS,
    )
)

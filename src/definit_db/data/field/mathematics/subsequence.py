from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Subsequence(Definition):
    forms = ("sub-sequences",)

    def _get_content(self) -> str:
        return f"""
A {SEQUENCE.key.get_reference(phrase="sequence")} derived from another {SEQUENCE.key.get_reference(phrase="sequence")}
by deleting zero or more {ITEM.key.get_reference(phrase="items")} without changing the relative
{ORDER.key.get_reference(phrase="order")} of the remaining
{ITEM.key.get_reference(phrase="items")}. Formally, a {SEQUENCE.key.get_reference(phrase="sequence")} (b_0, b_1, ...,
b_{{k-1}}) is a subsequence of (a_0, a_1, ..., a_{{n-1}}) if there exist
{INDEX.key.get_reference(phrase="indices")} 0 <= i_0 < i_1 < ... < i_{{k-1}} <= n-1 such that b_j = a_{{i_j}} for every
j. The selected {ITEM.key.get_reference(phrase="items")} need not be contiguous in the original
{SEQUENCE.key.get_reference(phrase="sequence")}.

---

The {SEQUENCE.key.get_reference(phrase="sequence")} (1, 3, 5) is a subsequence of (1, 2, 3, 4, 5): selecting
{INDEX.key.get_reference(phrase="indices")} 0, 2, 4 (values 1, 3, 5) preserves their relative
{ORDER.key.get_reference(phrase="order")} even though the
selected {ITEM.key.get_reference(phrase="items")} are not contiguous in the original
{SEQUENCE.key.get_reference(phrase="sequence")}.

The {SEQUENCE.key.get_reference(phrase="sequence")} (3, 1) is not a subsequence of (1, 2, 3, 4, 5), since no choice of
increasing {INDEX.key.get_reference(phrase="indices")} produces
the values 3 followed by 1.

:::question
In this example, is (1, 3, 5) a subsequence of (1, 2, 3, 4, 5)?
- A) No: the {ITEM.key.get_reference(phrase="items")} are not contiguous
- B) No: 5 is too large
- C) Only if the {SEQUENCE.key.get_reference(phrase="sequence")} is in reverse {ORDER.key.get_reference(phrase="order")}
- D) Yes: it is derived by deleting {ITEM.key.get_reference(phrase="items")} without changing the relative {ORDER.key.get_reference(phrase="order")} of the remaining ones
Correct: D
:::
"""


SUBSEQUENCE = _Subsequence(
    key=DefinitionKey(
        name="subsequence",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("sub-sequence",),
)

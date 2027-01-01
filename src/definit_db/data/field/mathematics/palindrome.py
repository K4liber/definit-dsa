from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.finite_sequence import FINITE_SEQUENCE
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Palindrome(Definition):
    def _get_content(self) -> str:
        return f"""
A {FINITE_SEQUENCE.key.get_reference(phrase="finite sequence")} that reads the same forwards and backwards. Formally, a
{SEQUENCE.key.get_reference(phrase="sequence")} of length n is a palindrome when, for every
{INDEX.key.get_reference(phrase="index")} i in [0, n-1], the
{ITEM.key.get_reference(phrase="item")} at position i equals the {ITEM.key.get_reference(phrase="item")} at position
n-1-i.

---

The {SEQUENCE.key.get_reference(phrase="sequence")} (1, 2, 3, 2, 1) has length 5. Comparing
{ITEM.key.get_reference(phrase="items")} from both ends: position 0
(value 1) matches position 4 (value 1), and position 1 (value 2) matches position 3 (value 2), so the
{SEQUENCE.key.get_reference(phrase="sequence")} is a
palindrome.

The {SEQUENCE.key.get_reference(phrase="sequence")} (1, 2, 3, 4) is not a palindrome, since position 0 (value 1)
does not match position 3 (value 4).

:::question
In this example, why is the {SEQUENCE.key.get_reference(phrase="sequence")} (1, 2, 3, 2, 1) a palindrome?
- A) Because it has no repeated {ITEM.key.get_reference(phrase="items")}
- B) Because it reads the same forwards and backwards: the {ITEM.key.get_reference(phrase="item")} at each {INDEX.key.get_reference(phrase="index")} i equals the {ITEM.key.get_reference(phrase="item")} at position n-1-i
- C) Because all {ITEM.key.get_reference(phrase="items")} are equal
- D) Because it has odd length
Correct: B
:::
"""


PALINDROME = _Palindrome(
    key=DefinitionKey(
        name="palindrome",
        field=FieldName.MATHEMATICS,
    )
)

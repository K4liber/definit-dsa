from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _MajorityElement(Definition):
    def _get_content(self) -> str:
        return f"""
An {ITEM.key.get_reference(phrase="element")} in a {SEQUENCE.key.get_reference(phrase="sequence")} that appears more
than half the total number of times. Formally, given a
{SEQUENCE.key.get_reference(phrase="sequence")} of n {ITEM.key.get_reference(phrase="elements")}, a majority element is
one that occurs more than n/2 times. A {SEQUENCE.key.get_reference(phrase="sequence")} may have at most one majority
element.

---

For the {SEQUENCE.key.get_reference(phrase="sequence")} (2, 2, 1, 1, 1, 2, 1), which has 7
{ITEM.key.get_reference(phrase="elements")}, the {ITEM.key.get_reference(phrase="item")} 1 occurs 4 times. Since 4 is
more than 7/2 = 3.5, 1 is the majority element of the {SEQUENCE.key.get_reference(phrase="sequence")}. The
{ITEM.key.get_reference(phrase="item")} 2 occurs only 3 times, which is not more than
3.5, so it is not a majority element.

:::question
In the {SEQUENCE.key.get_reference(phrase="sequence")} (6, 6, 2, 6, 2, 6, 2), which {ITEM.key.get_reference(phrase="item")} is the majority element?
- A) 2
- B) 6
- C) Both
- D) Neither
Correct: B
:::
"""


MAJORITY_ELEMENT = _MajorityElement(
    key=DefinitionKey(
        name="majority element",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["majority item"],
)

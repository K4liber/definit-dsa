from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _WorstCase(Definition):
    def _get_content(self) -> str:
        return f"""
The maximum {TIME_COMPLEXITY.key.get_reference("time complexity")} an
{ALGORITHM.key.get_reference()} can take over all {INPUT_DATA.key.get_reference("inputs")} of a given size.

It describes the least favorable {INPUT_DATA.key.get_reference(phrase="inputs")} or
{CONDITION.key.get_reference(phrase="conditions")} under which the {ALGORITHM.key.get_reference(phrase="algorithm")}
performs as slowly as possible.

---

For an {ALGORITHM.key.get_reference()} that searches a {SEQUENCE.key.get_reference()} of "100"
{ITEM.key.get_reference(phrase="items")} one by one for a target value, the worst case occurs when the target is the last
{ITEM.key.get_reference(phrase="item")} checked or absent from the
{SEQUENCE.key.get_reference(phrase="sequence")}, giving a {TIME_COMPLEXITY.key.get_reference(phrase="time complexity")} of "100" comparisons.

:::question
In this example, when does the worst case occur?
- A) When the target is the first {ITEM.key.get_reference(phrase="item")}
- B) When the {SEQUENCE.key.get_reference(phrase="sequence")} is empty
- C) When the target is in the middle
- D) When the target is the last {ITEM.key.get_reference(phrase="item")} checked or absent, giving 100 comparisons
Correct: D
:::
"""


WORST_CASE = _WorstCase(
    key=DefinitionKey(
        name="worst case",
        field=FieldName.MATHEMATICS,
    )
)

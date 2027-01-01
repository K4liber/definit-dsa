from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _BestCase(Definition):
    def _get_content(self) -> str:
        return f"""
The minimum {TIME_COMPLEXITY.key.get_reference("time complexity")} an
{ALGORITHM.key.get_reference()} can take for some {INPUT_DATA.key.get_reference("input")} of a given size.

It describes the most favorable {INPUT_DATA.key.get_reference(phrase="inputs")} or
{CONDITION.key.get_reference(phrase="conditions")} under which the {ALGORITHM.key.get_reference(phrase="algorithm")}
performs as fast as possible.

---

For an {ALGORITHM.key.get_reference()} that searches a {LIST.key.get_reference(phrase="list")} of "100"
{ITEM.key.get_reference(phrase="items")} one by one
for a target value, the best case occurs when the target is the first {ITEM.key.get_reference(phrase="item")}
checked, giving a {TIME_COMPLEXITY.key.get_reference(phrase="time complexity")} of a single comparison regardless of the
{LIST.key.get_reference(phrase="list")}'s length.

:::question
In this example, when does the best case occur?
- A) When the target is last
- B) When the target is absent
- C) When the {LIST.key.get_reference(phrase="list")} is in reverse {ORDER.key.get_reference(phrase="order")}
- D) When the target is the first {ITEM.key.get_reference(phrase="item")} checked, giving a {TIME_COMPLEXITY.key.get_reference(phrase="time complexity")} of a single comparison
Correct: D
:::
"""


BEST_CASE = _BestCase(
    key=DefinitionKey(
        name="best case",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("best-case complexity",),
)

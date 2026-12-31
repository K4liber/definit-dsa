from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.list import LIST
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.definitions.fundamental.condition import CONDITION
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM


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
"""


BEST_CASE = _BestCase(
    key=DefinitionKey(
        name="best case",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("best-case complexity",),
)

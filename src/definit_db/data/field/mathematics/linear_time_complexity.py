from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _LinearTimeComplexity(Definition):
    forms = ("linear time", "linear")

    def _get_content(self) -> str:
        return f"""
The {TIME_COMPLEXITY.key.get_reference(phrase="time complexity")} of an
{ALGORITHM.key.get_reference(phrase="algorithm")} is linear when its running time grows in
proportion to the size of its {INPUT_DATA.key.get_reference(phrase="input")} for large
{INPUT_DATA.key.get_reference(phrase="inputs")}. Twice the size requires roughly twice the work.

---

An {ALGORITHM.key.get_reference(phrase="algorithm")} that checks each {ITEM.key.get_reference(phrase="item")}
once, with a fixed amount of work per {ITEM.key.get_reference(phrase="item")}, makes 100 checks for 100
{ITEM.key.get_reference(phrase="items")} and 200 for 200.

:::question
When the {INPUT_DATA.key.get_reference(phrase="input")} grows from 500 to 1,000 {ITEM.key.get_reference(phrase="items")}, the work grows from 500 to 1,000 steps. Which option best classifies the {TIME_COMPLEXITY.key.get_reference(phrase="time complexity")}?
- A) When it always takes exactly one step
- B) When the time becomes twice as large with each additional {ITEM.key.get_reference(phrase="item")}
- C) When its running time grows in proportion to the {INPUT_DATA.key.get_reference(phrase="input")} size: twice the size needs roughly twice the work
- D) When the {INPUT_DATA.key.get_reference(phrase="input")} size does not matter
Correct: C
:::
"""


LINEAR_TIME_COMPLEXITY = _LinearTimeComplexity(
    key=DefinitionKey(name="linear time complexity", field=FieldName.MATHEMATICS),
)

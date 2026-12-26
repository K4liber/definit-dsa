from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM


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
"""


LINEAR_TIME_COMPLEXITY = _LinearTimeComplexity(
    key=DefinitionKey(name="linear time complexity", field=FieldName.MATHEMATICS),
)

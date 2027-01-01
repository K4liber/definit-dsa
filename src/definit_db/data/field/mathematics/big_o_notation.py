from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.array import ARRAY
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.asymptotic_behavior import ASYMPTOTIC_BEHAVIOR
from definit_db.data.field.mathematics.constant import CONSTANT
from definit_db.data.field.mathematics.constant_factor import CONSTANT_FACTOR
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.linear_time_complexity import LINEAR_TIME_COMPLEXITY
from definit_db.data.field.mathematics.lower_order_term import LOWER_ORDER_TERM
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.space_complexity import SPACE_COMPLEXITY
from definit_db.data.field.mathematics.term import TERM
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.upper_bound import UPPER_BOUND
from definit_db.data.field.mathematics.worst_case import WORST_CASE


class _BigONotation(Definition):
    forms = ("O(1)", "O(n log n)", "O(n)", "O(n/2)", "O(n^2)", "O(n^k)")

    def _get_content(self) -> str:
        return f"""
A mathematical notation used to describe the {ASYMPTOTIC_BEHAVIOR.key.get_reference(phrase="asymptotic behavior")} of a 
{FUNCTION.key.get_reference()}, particularly the {UPPER_BOUND.key.get_reference(phrase="upper bound")} of 
{TIME_COMPLEXITY.key.get_reference(phrase="time complexity")} or {SPACE_COMPLEXITY.key.get_reference(phrase="space complexity")} as the 
{INPUT_DATA.key.get_reference(phrase="input")} size grows. Big O notation characterizes an {UPPER_BOUND.key.get_reference(phrase="upper bound")} on growth rate,
not only the {WORST_CASE.key.get_reference(phrase="worst-case")} growth rate; the same
{UPPER_BOUND.key.get_reference(phrase="upper bound")} can describe other {INPUT_DATA.key.get_reference(phrase="input")}
behavior. This allows comparison of {ALGORITHM.key.get_reference(phrase="algorithm")}
{EFFICIENCY.key.get_reference()} independent of implementation details.

---

Example Big O classes:

O(1) — {CONSTANT.key.get_reference(phrase="constant")}: accessing an {ITEM.key.get_reference(phrase="element")} by
{INDEX.key.get_reference(phrase="index")} 
in an {ARRAY.key.get_reference(phrase="array")}

O(n) — {LINEAR_TIME_COMPLEXITY.key.get_reference(phrase="linear")}: scanning every
{ITEM.key.get_reference(phrase="element")} once


Big O drops {CONSTANT_FACTOR.key.get_reference(phrase="constant factors")} and
{LOWER_ORDER_TERM.key.get_reference(phrase="lower-order terms")}. An
{ALGORITHM.key.get_reference(phrase="algorithm")} that
performs 3n + 7 {OPERATION.key.get_reference(phrase="operations")} is O(n), not O(3n + 7), because for large n the
leading {TERM.key.get_reference(phrase="term")} dominates:


n = 1 000 000:  3n + 7 = 3 000 007  ≈  3n


The notation captures growth rate, not exact {OPERATION.key.get_reference(phrase="operation")} count.

:::question
An {ALGORITHM.key.get_reference(phrase="algorithm")} performs `3n + 7` {OPERATION.key.get_reference(phrase="operations")}. Which option best describes the growth captured by Big O notation?
- A) The exact number of seconds
- B) The {ASYMPTOTIC_BEHAVIOR.key.get_reference(phrase="asymptotic behavior")} of a {FUNCTION.key.get_reference(phrase="function")}, particularly the {UPPER_BOUND.key.get_reference(phrase="upper bound")} of {TIME_COMPLEXITY.key.get_reference(phrase="time complexity")} or {SPACE_COMPLEXITY.key.get_reference(phrase="space complexity")} as {INPUT_DATA.key.get_reference(phrase="input")} size grows
- C) The {INDEX.key.get_reference(phrase="index")} of {DATA.key.get_reference(phrase="data")}
- D) The number of {OPERATION.key.get_reference(phrase="operations")}
Correct: B
:::
"""


BIG_O_NOTATION = _BigONotation(
    key=DefinitionKey(
        name="big_o_notation",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("Big O",),
)

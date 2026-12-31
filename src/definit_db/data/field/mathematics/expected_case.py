from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.asymptotic_runtime import ASYMPTOTIC_RUNTIME
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.expected_value import EXPECTED_VALUE
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.partition_pivot import PARTITION_PIVOT
from definit_db.data.field.mathematics.quick_sort import QUICK_SORT
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _ExpectedCase(Definition):
    def _get_content(self) -> str:
        return f"""
The {EXPECTED_VALUE.key.get_reference("expected value")} of the
{TIME_COMPLEXITY.key.get_reference("time complexity")} of an {ALGORITHM.key.get_reference()} over a
{DISTRIBUTION.key.get_reference("probability distribution")} of {INPUT_DATA.key.get_reference("inputs")}.

It describes the {ALGORITHM.key.get_reference(phrase="algorithm")}'s typical {ASYMPTOTIC_RUNTIME.key.get_reference(phrase="runtime")} under the assumed
{INPUT_DATA.key.get_reference(phrase="input")} {DISTRIBUTION.key.get_reference(phrase="distribution")}.

---

{QUICK_SORT.key.get_reference("QuickSort")}'s expected case
{ASYMPTOTIC_RUNTIME.key.get_reference(phrase="runtime")} is
"{BIG_O_NOTATION.key.get_reference(phrase="O(n log n)")}" when the
{PARTITION_PIVOT.key.get_reference(phrase="pivot")} splits the
{INPUT_DATA.key.get_reference("input")} roughly in half on average across
{RANDOMNESS.key.get_reference(phrase="random")}
{INPUT_DATA.key.get_reference(phrase="inputs")}, even though a poor
{PARTITION_PIVOT.key.get_reference(phrase="pivot")} choice on some
{INPUT_DATA.key.get_reference(phrase="inputs")} can degrade its {TIME_COMPLEXITY.key.get_reference(phrase="time complexity")} to
"O(n²)".
"""


EXPECTED_CASE = _ExpectedCase(
    key=DefinitionKey(
        name="expected case",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("average case",),
)

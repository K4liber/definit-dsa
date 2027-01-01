from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.array import ARRAY
from definit_db.data.field.computer_science.computational_state import COMPUTATIONAL_STATE
from definit_db.data.field.computer_science.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.base_case import BASE_CASE
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.dynamic_programming import DYNAMIC_PROGRAMMING
from definit_db.data.field.mathematics.fibonacci import FIBONACCI
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.recurrence import RECURRENCE
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.subproblem import SUBPROBLEM
from definit_db.data.field.mathematics.table import TABLE


class _OneDimensionalDynamicProgramming(Definition):
    plain_mentions = ("dp",)

    def _get_content(self) -> str:
        return f"""
1D Dynamic Programming is a form of {DYNAMIC_PROGRAMMING.key.get_reference(phrase="dynamic programming")} where each 
{SUBPROBLEM.key.get_reference(phrase="subproblem")} {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} can be
represented by a single {INDEX.key.get_reference()}
over a {SEQUENCE.key.get_reference()}. It is often used when the {RECURRENCE.key.get_reference()} depends on earlier 
positions in one {ORDER.key.get_reference(phrase="ordered")} dimension.

---

{COMPUTATION.key.get_reference(phrase="Calculating")} the {FIBONACCI.key.get_reference(phrase="Fibonacci")} number F(6)
using a 1D 
{TABLE.key.get_reference(phrase="table")}, where each {SUBPROBLEM.key.get_reference()}
{COMPUTATIONAL_STATE.key.get_reference(phrase="state")} is a single
{INDEX.key.get_reference()} i:


dp = [0] * 7 ← {MEMORY_ALLOCATION.key.get_reference(phrase="allocate")} a {SEQUENCE.key.get_reference()} of length 7

dp[0] = 0 ← {BASE_CASE.key.get_reference(phrase="base case")}

dp[1] = 1 ← {BASE_CASE.key.get_reference(phrase="base case")}

dp[2] = dp[1] + dp[0] = 1

dp[3] = dp[2] + dp[1] = 2

dp[4] = dp[3] + dp[2] = 3

dp[5] = dp[4] + dp[3] = 5

dp[6] = dp[5] + dp[4] = 8


Each entry depends only on the two preceding {INDEX.key.get_reference(phrase="indices")} — a single {ORDER.key.get_reference(phrase="ordered")} dimension —
so one {ARRAY.key.get_reference(phrase="array")} is sufficient to {STORAGE.key.get_reference(phrase="store")} all
{SUBPROBLEM.key.get_reference(phrase="subproblem")}
{RESULT.key.get_reference(phrase="results")}.

:::question
In 1D dynamic programming, how is each {SUBPROBLEM.key.get_reference(phrase="subproblem")} {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} represented?
- A) By multiple {INDEX.key.get_reference(phrase="indices")}
- B) By a single {INDEX.key.get_reference(phrase="index")} over a {SEQUENCE.key.get_reference(phrase="sequence")}
- C) By a {TABLE.key.get_reference(phrase="table")} with two {INDEX.key.get_reference(phrase="indices")}
- D) By a {RECURRENCE.key.get_reference(phrase="recurrence")} alone
Correct: B
:::
"""


ONE_DIMENSIONAL_DYNAMIC_PROGRAMMING = _OneDimensionalDynamicProgramming(
    key=DefinitionKey(
        name="1D Dynamic Programming",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("1D DP", "one-dimensional DP", "linear DP"),
)

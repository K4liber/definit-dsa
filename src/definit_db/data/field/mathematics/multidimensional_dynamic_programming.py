from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computational_state import COMPUTATIONAL_STATE
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.axis import AXIS
from definit_db.data.field.mathematics.base_case import BASE_CASE
from definit_db.data.field.mathematics.dynamic_programming import DYNAMIC_PROGRAMMING
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.matrix import MATRIX
from definit_db.data.field.mathematics.one_dimensional_dynamic_programming import ONE_DIMENSIONAL_DYNAMIC_PROGRAMMING
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.recurrence import RECURRENCE
from definit_db.data.field.mathematics.subproblem import SUBPROBLEM
from definit_db.data.field.mathematics.table import TABLE


class _MultidimensionalDynamicProgramming(Definition):
    plain_mentions = ("dp", "space")

    def _get_content(self) -> str:
        return f"""
Multidimensional Dynamic Programming is a form of 
{DYNAMIC_PROGRAMMING.key.get_reference(phrase="dynamic programming")} where each 
{SUBPROBLEM.key.get_reference(phrase="subproblem")} {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} is
identified by multiple
{INDEX.key.get_reference(phrase="indices")}. Unlike 
{ONE_DIMENSIONAL_DYNAMIC_PROGRAMMING.key.get_reference(phrase="1D dynamic programming")}, it
{STORAGE.key.get_reference(phrase="stores")} {COMPUTATIONAL_STATE.key.get_reference(phrase="states")} across a
multi-{AXIS.key.get_reference(phrase="axis")} structure such as a {MATRIX.key.get_reference()}.

---

Count the number of {PATH.key.get_reference(phrase="paths")} from (0,0) to
(2,2) in a {MATRIX.key.get_reference(phrase="grid")}, moving only right or down.
Each {SUBPROBLEM.key.get_reference()} {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} is identified by two
{INDEX.key.get_reference(phrase="indices")} (i, j)
and {STORAGE.key.get_reference(phrase="stored")} in a {MATRIX.key.get_reference()}:

dp[i][j] = number of {PATH.key.get_reference(phrase="paths")} to reach cell
(i, j).

{BASE_CASE.key.get_reference(phrase="Base case")} 1: dp[0][j] = 1 (only one way: go right along the top row).

{BASE_CASE.key.get_reference(phrase="Base case")} 2: dp[i][0] = 1 (only one way: go down along the left column).

{RECURRENCE.key.get_reference(phrase="Recurrence")}: dp[i][j] = dp[i-1][j] + dp[i][j-1].

After filling the {TABLE.key.get_reference(phrase="table")}, the {MATRIX.key.get_reference(phrase="matrix")} is:

Row 0: 1, 1, 1

Row 1: 1, 2, 3

Row 2: 1, 3, 6

There are 6 {PATH.key.get_reference(phrase="paths")} from (0,0) to (2,2). The
{COMPUTATIONAL_STATE.key.get_reference(phrase="state")} space is two-dimensional (row ×
column),
which is why a single {INDEX.key.get_reference()}, as in 
{ONE_DIMENSIONAL_DYNAMIC_PROGRAMMING.key.get_reference(phrase="1D dynamic programming")}, is not sufficient.

:::question
How does multidimensional dynamic programming differ from {ONE_DIMENSIONAL_DYNAMIC_PROGRAMMING.key.get_reference(phrase="1D dynamic programming")}?
- A) It uses a single {INDEX.key.get_reference(phrase="index")}
- B) It does not {STORAGE.key.get_reference(phrase="store")} {COMPUTATIONAL_STATE.key.get_reference(phrase="states")}
- C) Each {SUBPROBLEM.key.get_reference(phrase="subproblem")} {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} is identified by multiple {INDEX.key.get_reference(phrase="indices")}, {STORAGE.key.get_reference(phrase="stored")} across a multi-{AXIS.key.get_reference(phrase="axis")} structure such as a {MATRIX.key.get_reference(phrase="matrix")}
- D) It avoids {SUBPROBLEM.key.get_reference(phrase="subproblems")}
Correct: C
:::
"""


MULTIDIMENSIONAL_DYNAMIC_PROGRAMMING = _MultidimensionalDynamicProgramming(
    key=DefinitionKey(
        name="Multidimensional Dynamic Programming",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["multidimensional DP"],
)

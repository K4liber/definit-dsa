from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.optimal_solution import OPTIMAL_SOLUTION
from definit_db.data.field.mathematics.optimal_substructure import OPTIMAL_SUBSTRUCTURE
from definit_db.data.field.mathematics.overlapping_subproblems import OVERLAPPING_SUBPROBLEMS
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.subproblem import SUBPROBLEM


class _DynamicProgramming(Definition):
    forms = ("dp",)
    plain_mentions = ("type",)

    def _get_content(self) -> str:
        return f"""
A type of {ALGORITHM.key.get_reference()} that {SOLUTION.key.get_reference(phrase="solves")} a {PROBLEM.key.get_reference()} by breaking it down into simpler
{SUBPROBLEM.key.get_reference("subproblems")} and {STORAGE.key.get_reference(phrase="storing")} their {SOLUTION.key.get_reference("solutions")} to avoid
redundant {COMPUTATION.key.get_reference(phrase="computations")}. Dynamic programming is particularly
{EFFICIENCY.key.get_reference("efficient")} for
{PROBLEM.key.get_reference(phrase="problems")} that exhibit {OVERLAPPING_SUBPROBLEMS.key.get_reference(phrase="overlapping subproblems")} and
{OPTIMAL_SUBSTRUCTURE.key.get_reference(phrase="optimal substructure")}, enabling the construction of an
{OPTIMAL_SOLUTION.key.get_reference("optimal solution")} by reusing previously
{COMPUTATION.key.get_reference(phrase="computed")} {RESULT.key.get_reference(phrase="results")}.

---

To {COMPUTATION.key.get_reference(phrase="compute")} the number at position "5" in the
{SEQUENCE.key.get_reference(phrase="sequence")} "1", "1", "2", "3", "5" 
where each number is the sum of the previous two, dynamic programming {STORAGE.key.get_reference(phrase="stores")} the
{SOLUTION.key.get_reference()} of each {SUBPROBLEM.key.get_reference()}, each earlier position, once and reuses 
it, so position "3" is {COMPUTATION.key.get_reference(phrase="computed")} a single time instead of repeatedly.

:::question
A {COMPUTATION.key.get_reference(phrase="computation")} {STORAGE.key.get_reference(phrase="stores")} each earlier position once and reuses it. Which option describes this approach?
- A) By checking every candidate
- B) By guessing
- C) By breaking it into simpler {SUBPROBLEM.key.get_reference(phrase="subproblems")} and {STORAGE.key.get_reference(phrase="storing")} their {SOLUTION.key.get_reference(phrase="solutions")} to avoid redundant {COMPUTATION.key.get_reference(phrase="computations")}
- D) By {SOLUTION.key.get_reference(phrase="solving")} every {SUBPROBLEM.key.get_reference(phrase="subproblem")} from scratch
Correct: C
:::
"""


DYNAMIC_PROGRAMMING = _DynamicProgramming(
    key=DefinitionKey(
        name="dynamic_programming",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("DP",),
)

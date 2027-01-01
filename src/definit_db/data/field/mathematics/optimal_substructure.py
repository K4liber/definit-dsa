from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.optimal_solution import OPTIMAL_SOLUTION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.subproblem import SUBPROBLEM


class _OptimalSubstructure(Definition):
    def _get_content(self) -> str:
        return f"""
A {PROBLEM.key.get_reference(phrase="problem")} is said to have optimal substructure if an
{OPTIMAL_SOLUTION.key.get_reference(phrase="optimal solution")} can be constructed from
{OPTIMAL_SOLUTION.key.get_reference(phrase="optimal solutions")} of its
{SUBPROBLEM.key.get_reference(phrase="subproblems")}.

---

The {PROBLEM.key.get_reference(phrase="problem")} of finding the largest of the
numbers "2", "9", and "4" has optimal substructure: its
{OPTIMAL_SOLUTION.key.get_reference(phrase="optimal solution")} "9" is the larger of "2" and the
{OPTIMAL_SOLUTION.key.get_reference(phrase="optimal solution")} of the
{SUBPROBLEM.key.get_reference(phrase="subproblem")} "find the largest of "9" and "4"".

:::question
The best route from A to D combines the best routes from A to C and from C to D. Which option describes this property?
- A) When it has no {SUBPROBLEM.key.get_reference(phrase="subproblems")}
- B) When every {SOLUTION.key.get_reference(phrase="solution")} is {OPTIMAL_SOLUTION.key.get_reference(phrase="optimal")}
- C) When an {OPTIMAL_SOLUTION.key.get_reference(phrase="optimal solution")} can be constructed from {OPTIMAL_SOLUTION.key.get_reference(phrase="optimal solutions")} of its {SUBPROBLEM.key.get_reference(phrase="subproblems")}
- D) When it cannot be {SOLUTION.key.get_reference(phrase="solved")}
Correct: C
:::
"""


OPTIMAL_SUBSTRUCTURE = _OptimalSubstructure(
    key=DefinitionKey(
        name="optimal_substructure",
        field=FieldName.MATHEMATICS,
    )
)

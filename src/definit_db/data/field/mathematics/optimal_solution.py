from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.criterion import CRITERION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.term import TERM


class _OptimalSolution(Definition):
    forms = ("optimal", "optimal solutions")

    def _get_content(self) -> str:
        return f"""
A {SOLUTION.key.get_reference(phrase="solution")} that is the best among all possible
{SOLUTION.key.get_reference(phrase="solutions")}, often in {TERM.key.get_reference(phrase="terms")} of a specific
{CRITERION.key.get_reference(phrase="criterion")}.

---

Consider the {PROBLEM.key.get_reference(phrase="problem")} "choose an even number
from "2", "4", "5", and "7"". Both "2" and "4" are valid {SOLUTION.key.get_reference(phrase="solutions")}, since each
satisfies the {PROBLEM.key.get_reference(phrase="problem")}. Under the {CRITERION.key.get_reference(phrase="criterion")}
of picking the largest such number, "4" is the optimal solution.

:::question
From 3, 6, 9, and 10, which number is the optimal {SOLUTION.key.get_reference(phrase="solution")} when the {PROBLEM.key.get_reference(phrase="problem")} is to choose the smallest odd number?
- A) 3
- B) 6
- C) 9
- D) 10
Correct: A
:::
"""


OPTIMAL_SOLUTION = _OptimalSolution(
    key=DefinitionKey(
        name="optimal_solution",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["best solution"],
)

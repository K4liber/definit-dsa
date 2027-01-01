from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.constraint import CONSTRAINT
from definit_db.data.field.mathematics.feasible_solution import FEASIBLE_SOLUTION
from definit_db.data.field.mathematics.objective_function import OBJECTIVE_FUNCTION
from definit_db.data.field.mathematics.optimal_solution import OPTIMAL_SOLUTION
from definit_db.data.field.mathematics.optimization import OPTIMIZATION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.solution import SOLUTION


class _MathematicalProgramming(Definition):
    plain_mentions = (
        "limited",
        "limits",
        "plan",
        "products",
    )

    def _get_content(self) -> str:
        return f"""
A mathematical approach to finding the 
{OPTIMAL_SOLUTION.key.get_reference("optimal solution")} to a {PROBLEM.key.get_reference()} by
{OPTIMIZATION.key.get_reference("optimizing")} an {OBJECTIVE_FUNCTION.key.get_reference(phrase="objective function")} subject to
{CONSTRAINT.key.get_reference("constraints")}. The goal is to maximize or minimize the
{OBJECTIVE_FUNCTION.key.get_reference(phrase="objective function")} while ensuring the
{SOLUTION.key.get_reference(phrase="solution")} is a
{FEASIBLE_SOLUTION.key.get_reference(phrase="feasible solution")}.

---

A factory {PROBLEM.key.get_reference()} of maximizing profit from producing two products, subject to a limited 
number of labor hours and raw materials as {CONSTRAINT.key.get_reference("constraints")},
is a case of mathematical programming: the profit formula is the 
{OBJECTIVE_FUNCTION.key.get_reference(phrase="objective function")}, every production plan that respects the labor and material limits is a 
{FEASIBLE_SOLUTION.key.get_reference(phrase="feasible solution")}, and the plan yielding the highest profit among them is the 
{OPTIMAL_SOLUTION.key.get_reference("optimal solution")}.

:::question
What does mathematical programming do?
- A) Finds a {FEASIBLE_SOLUTION.key.get_reference(phrase="feasible solution")} without an {OBJECTIVE_FUNCTION.key.get_reference(phrase="objective function")}
- B) Proves that every {PROBLEM.key.get_reference(phrase="problem")} has an {OPTIMAL_SOLUTION.key.get_reference(phrase="optimal solution")}
- C) Finds only the first {SOLUTION.key.get_reference(phrase="solution")}
- D) Finds the {OPTIMAL_SOLUTION.key.get_reference(phrase="optimal solution")} to a {PROBLEM.key.get_reference(phrase="problem")} by {OPTIMIZATION.key.get_reference(phrase="optimizing")} an {OBJECTIVE_FUNCTION.key.get_reference(phrase="objective function")} subject to {CONSTRAINT.key.get_reference(phrase="constraints")}
Correct: D
:::
"""


MATHEMATICAL_PROGRAMMING = _MathematicalProgramming(
    DefinitionKey(name="mathematical programming", field=FieldName.MATHEMATICS),
    aliases=["mathematical optimization"],
)

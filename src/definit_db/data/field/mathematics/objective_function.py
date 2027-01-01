from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.delivery_route_problem import DELIVERY_ROUTE_PROBLEM
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.optimal_solution import OPTIMAL_SOLUTION
from definit_db.data.field.mathematics.optimization import OPTIMIZATION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.solution import SOLUTION


class _ObjectiveFunction(Definition):
    plain_mentions = ("means",)

    def _get_content(self) -> str:
        return f"""
A {FUNCTION.key.get_reference()} that represents the goal or objective 
to be {OPTIMIZATION.key.get_reference("optimized")} in a {PROBLEM.key.get_reference()}. 
The objective function is either maximized or minimized to find the
{OPTIMAL_SOLUTION.key.get_reference(phrase="best solution")}, and its value determines 
the quality of any given {SOLUTION.key.get_reference(phrase="solution")}.

---

For a {DELIVERY_ROUTE_PROBLEM.key.get_reference(phrase="delivery-route problem")}, the total distance traveled is the objective function: it is a
{FUNCTION.key.get_reference()} of the chosen route, and {OPTIMIZATION.key.get_reference("optimizing")} the route means
minimizing this {FUNCTION.key.get_reference(phrase="function")}'s value to find the
shortest route among all valid routes.

:::question
In this example, what does {OPTIMIZATION.key.get_reference(phrase="optimizing")} the route achieve?
- A) Maximizing the distance
- B) Minimizing this {FUNCTION.key.get_reference(phrase="function")}'s value to find the shortest route
- C) Ignoring the distance
- D) Choosing routes randomly
Correct: B
:::
"""


OBJECTIVE_FUNCTION = _ObjectiveFunction(
    DefinitionKey(name="objective function", field=FieldName.MATHEMATICS),
    aliases=["cost function"],
)

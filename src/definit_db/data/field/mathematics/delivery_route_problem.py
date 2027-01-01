from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.constraint import CONSTRAINT
from definit_db.data.field.mathematics.optimization import OPTIMIZATION
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.set import SET
from definit_db.data.field.mathematics.window import WINDOW


class _DeliveryRouteProblem(Definition):
    def _get_content(self) -> str:
        return f"""
An {OPTIMIZATION.key.get_reference()} {PROBLEM.key.get_reference()} in which one or more vehicles must deliver goods
from a depot to a {SET.key.get_reference()} of locations, and the goal is to choose routes that satisfy the
{CONSTRAINT.key.get_reference("constraints")} of the task (such as vehicle capacity, delivery time 
{WINDOW.key.get_reference("windows")}, or the requirement that each location is visited exactly once) 
while keeping a cost such as the total distance traveled as low as possible.

---

A depot must deliver packages to four locations. Each vehicle can carry at most 10 packages, and each location must be
visited exactly once. Finding an assignment of locations to vehicles and an
{ORDER.key.get_reference(phrase="ordering")} of stops for each vehicle, so that
no vehicle exceeds its capacity {CONSTRAINT.key.get_reference(phrase="constraint")} while the total distance traveled is
kept small, is a delivery-route problem.

:::question
A vehicle has a capacity {CONSTRAINT.key.get_reference(phrase="constraint")} of 10 packages. Which load satisfies it?
- A) 8 packages
- B) 12 packages
- C) 15 packages
- D) 20 packages
Correct: A
:::
"""


DELIVERY_ROUTE_PROBLEM = _DeliveryRouteProblem(
    key=DefinitionKey(
        name="delivery-route problem",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("vehicle routing problem", "VRP"),
)

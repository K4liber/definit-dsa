from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.constraint import CONSTRAINT
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.optimal_solution import OPTIMAL_SOLUTION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.weight import WEIGHT


class _FeasibleSolution(Definition):
    plain_mentions = (
        "limit",
        "limited",
    )

    def _get_content(self) -> str:
        return f"""
A {SOLUTION.key.get_reference()} to a {PROBLEM.key.get_reference()} 
that satisfies all the {CONSTRAINT.key.get_reference("constraints")}. A feasible solution may not be 
{OPTIMAL_SOLUTION.key.get_reference(phrase="optimal")}, but it meets all the requirements and restrictions 
of the {PROBLEM.key.get_reference(phrase="problem")}.

---

For a packing {PROBLEM.key.get_reference()} limited to a {WEIGHT.key.get_reference(phrase="weight")}
{CONSTRAINT.key.get_reference()} of "10kg", any 
selection of {ITEM.key.get_reference(phrase="items")} whose combined {WEIGHT.key.get_reference(phrase="weight")}
does not exceed "10kg" is a feasible
solution, 
even if a different selection would pack more value into the same limit.

:::question
In this example, what makes a selection of {ITEM.key.get_reference(phrase="items")} a feasible {SOLUTION.key.get_reference(phrase="solution")}?
- A) It packs the most value possible
- B) It exceeds 10kg
- C) It ignores the {CONSTRAINT.key.get_reference(phrase="constraint")}
- D) Its combined {WEIGHT.key.get_reference(phrase="weight")} does not exceed 10kg, even if another selection packs more value
Correct: D
:::
"""


FEASIBLE_SOLUTION = _FeasibleSolution(DefinitionKey(name="feasible solution", field=FieldName.MATHEMATICS))

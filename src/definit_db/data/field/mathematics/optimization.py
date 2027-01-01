from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.constraint import CONSTRAINT
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.resources import RESOURCES
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.subset import SUBSET
from definit_db.data.field.mathematics.subset_sum import SUBSET_SUM


class _Optimization(Definition):
    forms = ("optimized", "optimizing")

    plain_mentions = (
        "process",
        "reducing",
    )

    def _get_content(self) -> str:
        return f"""
The process of improving an {ALGORITHM.key.get_reference()} or {SOLUTION.key.get_reference()} to make it more 
{EFFICIENCY.key.get_reference(phrase="efficient")} by reducing {RESOURCES.key.get_reference(phrase="resource")}
consumption. Optimization 
involves finding the best approach to {SOLUTION.key.get_reference(phrase="solve")} a {PROBLEM.key.get_reference()} within given 
{CONSTRAINT.key.get_reference("constraints")}, often by minimizing costs or maximizing benefits.

---

A first {SOLUTION.key.get_reference()} to the {SUBSET_SUM.key.get_reference(phrase="subset sum")} {PROBLEM.key.get_reference()} checks
every possible {SUBSET.key.get_reference()} before answering. Optimizing this
{SOLUTION.key.get_reference(phrase="solution")} to stop as soon as a {SUBSET.key.get_reference(phrase="subset")}
satisfying the target-sum {CONSTRAINT.key.get_reference()} is found avoids examining the remaining
{SUBSET.key.get_reference(phrase="subsets")}, reducing the work performed.

:::question
An {ALGORITHM.key.get_reference(phrase="algorithm")} is changed to use fewer {RESOURCES.key.get_reference(phrase="resources")} while still {SOLUTION.key.get_reference(phrase="solving")} within the same {CONSTRAINT.key.get_reference(phrase="constraints")}. Which option best classifies this change?
- A) Increasing {RESOURCES.key.get_reference(phrase="resource")} usage
- B) Reducing {RESOURCES.key.get_reference(phrase="resource")} consumption while {SOLUTION.key.get_reference(phrase="solving")} a {PROBLEM.key.get_reference(phrase="problem")} within given {CONSTRAINT.key.get_reference(phrase="constraints")}
- C) Ignoring {CONSTRAINT.key.get_reference(phrase="constraints")}
- D) Making the {SOLUTION.key.get_reference(phrase="solution")} worse
Correct: B
:::
"""


OPTIMIZATION = _Optimization(
    key=DefinitionKey(
        name="optimization",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["optimisation"],
)

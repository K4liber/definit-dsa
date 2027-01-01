from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.parallelism import PARALLELISM
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.binary_search import BINARY_SEARCH
from definit_db.data.field.mathematics.complexity import COMPLEXITY
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.recursion import RECURSION
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.subproblem import SUBPROBLEM


class _HalfAndHalfApproach(Definition):
    plain_mentions = (
        "balanced",
        "reduced",
    )

    def _get_content(self) -> str:
        return f"""
A {ALGORITHM.key.get_reference()} design approach that {SOLUTION.key.get_reference(phrase="solves")} a {PROBLEM.key.get_reference()} by dividing it 
into two equal or nearly equal halves, {SOLUTION.key.get_reference(phrase="solving")} each half independently (often using {RECURSION.key.get_reference()}), 
and then combining the {SOLUTION.key.get_reference("solutions")} from both halves. This approach is particularly 
{EFFICIENCY.key.get_reference(phrase="efficient")} for {PROBLEM.key.get_reference(phrase="problems")} where the 
{SUBPROBLEM.key.get_reference("subproblems")} can be balanced and 
{SOLUTION.key.get_reference(phrase="solved")} in {PARALLELISM.key.get_reference(phrase="parallel")} or sequentially with reduced {COMPLEXITY.key.get_reference()}.

---

{BINARY_SEARCH.key.get_reference("Binary search")} applies the half-and-half approach: to find "9" in the 
{SEQUENCE.key.get_reference("sequence")} "1, 3, 5, 7, 9, 11, 13", it compares "9" to the middle 
{ITEM.key.get_reference("element")} "7", 
discards the half that cannot contain the target, and repeats the same halving step on the remaining 
"9, 11, 13" until the {SOLUTION.key.get_reference("solution")} is found.

:::question
A {PROBLEM.key.get_reference(phrase="problem")} is split into two nearly equal parts, each part is {SOLUTION.key.get_reference(phrase="solved")} independently, and the {SOLUTION.key.get_reference(phrase="solutions")} are combined. Which option describes this approach?
- A) By dividing it into four parts
- B) By dividing it into two equal or nearly equal halves, {SOLUTION.key.get_reference(phrase="solving")} each half independently, and combining the {SOLUTION.key.get_reference(phrase="solutions")}
- C) By {SOLUTION.key.get_reference(phrase="solving")} it whole
- D) By guessing
Correct: B
:::
"""


HALF_AND_HALF_APPROACH = _HalfAndHalfApproach(
    key=DefinitionKey(
        name="half_and_half_approach",
        field=FieldName.MATHEMATICS,
    )
)

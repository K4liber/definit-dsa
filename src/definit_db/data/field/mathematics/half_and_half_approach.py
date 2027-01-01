from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.parallelism import PARALLELISM
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.complexity import COMPLEXITY
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.merge_sort import MERGE_SORT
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

{MERGE_SORT.key.get_reference("Merge sort")} applies the half-and-half approach to the
{SEQUENCE.key.get_reference("sequence")} "5, 2, 8, 1": it divides the {SEQUENCE.key.get_reference()} into "5, 2" and
"8, 1", {SOLUTION.key.get_reference(phrase="solves")} each half independently to obtain "2, 5" and "1, 8", and then
combines those two {SOLUTION.key.get_reference(phrase="solutions")} into "1, 2, 5, 8". This approach discards no
halves and combines both {SOLUTION.key.get_reference(phrase="solutions")}.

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

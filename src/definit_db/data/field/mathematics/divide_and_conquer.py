from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.array import ARRAY
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.base_case import BASE_CASE
from definit_db.data.field.mathematics.bottom_up_approach import BOTTOM_UP_APPROACH
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.merge import MERGE
from definit_db.data.field.mathematics.optimal_solution import OPTIMAL_SOLUTION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.recursion import RECURSION
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.subproblem import SUBPROBLEM


class _DivideAndConquer(Definition):
    plain_mentions = (
        "independence",
        "type",
    )

    def _get_content(self) -> str:
        return f"""
A type of {ALGORITHM.key.get_reference()} that {SOLUTION.key.get_reference(phrase="solves")} a {PROBLEM.key.get_reference()} by
{RECURSION.key.get_reference("recursively")} breaking it down into smaller
{SUBPROBLEM.key.get_reference("subproblems")}, {SOLUTION.key.get_reference(phrase="solving")} each {SUBPROBLEM.key.get_reference(phrase="subproblem")}
independently, and then combining their {SOLUTION.key.get_reference("solutions")} to form a
{SOLUTION.key.get_reference(phrase="solution")} to the original {PROBLEM.key.get_reference(phrase="problem")}. Divide
and conquer {ALGORITHM.key.get_reference(phrase="algorithms")} often lead to
{EFFICIENCY.key.get_reference(phrase="efficient")} and elegant {SOLUTION.key.get_reference(phrase="solutions")}. They
may or may not always produce the {OPTIMAL_SOLUTION.key.get_reference("optimal solution")}.

---

{SORTING.key.get_reference(phrase="Sorting")} the {ARRAY.key.get_reference(phrase="array")} [5, 2, 8, 1] by
{RECURSION.key.get_reference(phrase="recursively")} splitting it in half, {SORTING.key.get_reference(phrase="sorting")}
each half independently, and {MERGE.key.get_reference(phrase="merging")} the
{SORTING.key.get_reference(phrase="sorted")} halves back together:

Divide:


[5, 2, 8, 1]


├─[5, 2]

│├─[5]  ← {BASE_CASE.key.get_reference(phrase="base case")}, a single {ITEM.key.get_reference(phrase="element")} is
already {SORTING.key.get_reference(phrase="sorted")}

│└─[2]  ← {BASE_CASE.key.get_reference(phrase="base case")}

└─[8, 1]

─├─[8]  ← {BASE_CASE.key.get_reference(phrase="base case")}

─└─[1]  ← {BASE_CASE.key.get_reference(phrase="base case")}

Conquer ({MERGE.key.get_reference(phrase="merge")} {SORTING.key.get_reference(phrase="sorted")} halves
{BOTTOM_UP_APPROACH.key.get_reference(phrase="bottom-up")}):


[5] + [2] → [2, 5]

[8] + [1] → [1, 8]


Combine:


[2, 5] + [1, 8] → [1, 2, 5, 8]


Each {SUBPROBLEM.key.get_reference(phrase="subproblem")} ([5,2] and [8,1]) is {SOLUTION.key.get_reference(phrase="solved")} entirely independently before the
{RESULT.key.get_reference(phrase="results")} are combined — this independence is the hallmark of divide and conquer.

:::question
How does divide and conquer {SOLUTION.key.get_reference(phrase="solve")} a {PROBLEM.key.get_reference(phrase="problem")}?
- A) By {SOLUTION.key.get_reference(phrase="solving")} it in one step
- B) By {RECURSION.key.get_reference(phrase="recursively")} breaking it into smaller {SUBPROBLEM.key.get_reference(phrase="subproblems")}, {SOLUTION.key.get_reference(phrase="solving")} each independently, and combining their {SOLUTION.key.get_reference(phrase="solutions")}
- C) By checking all candidates
- D) By guessing
Correct: B
:::
"""


DIVIDE_AND_CONQUER = _DivideAndConquer(
    key=DefinitionKey(
        name="divide_and_conquer",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("D&C", "divide-and-conquer"),
)

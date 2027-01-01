from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.base_case import BASE_CASE
from definit_db.data.field.mathematics.call import CALL
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.fibonacci import FIBONACCI
from definit_db.data.field.mathematics.overlapping_subproblems import OVERLAPPING_SUBPROBLEMS
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.recursion import RECURSION
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.subproblem import SUBPROBLEM
from definit_db.data.field.mathematics.term import TERM


class _TopDownApproach(Definition):
    def _get_content(self) -> str:
        return f"""
A {ALGORITHM.key.get_reference()} design approach that breaks a {PROBLEM.key.get_reference()} into smaller
{SUBPROBLEM.key.get_reference("subproblems")} and {SOLUTION.key.get_reference(phrase="solves")} them using {RECURSION.key.get_reference()}. The top-down
approach typically {STORAGE.key.get_reference(phrase="stores")} {RESULT.key.get_reference(phrase="results")} of
{SUBPROBLEM.key.get_reference(phrase="subproblems")} when the
{PROBLEM.key.get_reference(phrase="problem")} exhibits {OVERLAPPING_SUBPROBLEMS.key.get_reference(phrase="overlapping subproblems")}, avoiding redundant
work and building {SOLUTION.key.get_reference(phrase="solutions")}
from those {STORAGE.key.get_reference(phrase="stored")} {RESULT.key.get_reference(phrase="results")}.

---

To {COMPUTATION.key.get_reference(phrase="compute")} the 5th {TERM.key.get_reference(phrase="term")} of the {FIBONACCI.key.get_reference()}
{SEQUENCE.key.get_reference(phrase="sequence")} via {RECURSION.key.get_reference()}, a 
top-down approach expresses "F5" as "F4 + F3", and "F4" as "F3 + F2", each {CALL.key.get_reference(phrase="call")}
breaking the 
{PROBLEM.key.get_reference()} into smaller {SUBPROBLEM.key.get_reference("subproblems")}. Because "F3" is needed by 
both "F4" and "F5", its {RESULT.key.get_reference(phrase="result")} is {STORAGE.key.get_reference(phrase="stored")} the first time it is {COMPUTATION.key.get_reference(phrase="computed")} and
reused the second time, exploiting the 
{OVERLAPPING_SUBPROBLEMS.key.get_reference(phrase="overlapping subproblems")}.

:::question
`F(6)` is expressed as `F(5) + F(4)`, each {CALL.key.get_reference(phrase="call")} breaks the {PROBLEM.key.get_reference(phrase="problem")} into smaller {SUBPROBLEM.key.get_reference(phrase="subproblems")}, and repeated {RESULT.key.get_reference(phrase="results")} are {STORAGE.key.get_reference(phrase="stored")}. Which option describes this approach?
- A) By {SOLUTION.key.get_reference(phrase="solving")} repeatedly from {BASE_CASE.key.get_reference(phrase="base cases")}
- B) By guessing
- C) By {SOLUTION.key.get_reference(phrase="solving")} every {SUBPROBLEM.key.get_reference(phrase="subproblem")} independently
- D) By breaking it into smaller {SUBPROBLEM.key.get_reference(phrase="subproblems")} and {SOLUTION.key.get_reference(phrase="solving")} them using {RECURSION.key.get_reference(phrase="recursion")}, often {STORAGE.key.get_reference(phrase="storing")} {RESULT.key.get_reference(phrase="results")} to avoid redundant work
Correct: D
:::
"""


TOP_DOWN_APPROACH = _TopDownApproach(
    key=DefinitionKey(
        name="top_down_approach",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["top-down"],
)

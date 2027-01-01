from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.branch import BRANCH
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.recursion import RECURSION
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.subproblem import SUBPROBLEM


class _OverlappingSubProblems(Definition):
    forms = ("overlapping subproblem",)

    def _get_content(self) -> str:
        return f"""
A {PROBLEM.key.get_reference()} is said to have overlapping {SUBPROBLEM.key.get_reference(phrase="subproblems")} if the
{PROBLEM.key.get_reference(phrase="problem")} can be broken down into smaller, simpler
{SUBPROBLEM.key.get_reference(phrase="subproblems")} that are reused several times.

---

In a {SEQUENCE.key.get_reference(phrase="sequence")} of numbers where each
equals the sum of the previous two — 
"1", "1", "2", "3", "5" — finding the value at position "5" by naive {RECURSION.key.get_reference(phrase="recursion")} 
expands as:

F(5) = F(4) + F(3)

a) {SOLUTION.key.get_reference(phrase="solving")} F(4):

F(4) = F(3) + F(2) → F(3) and F(2) {SOLUTION.key.get_reference(phrase="solved")} here

F(3) = F(2) + F(1) → F(2) and F(1) {SOLUTION.key.get_reference(phrase="solved")} here

b) and on the other {BRANCH.key.get_reference(phrase="branch")} of F(5), {SOLUTION.key.get_reference(phrase="solving")} F(3):

F(3) = F(2) + F(1) → F(3), F(2), and F(1) {SOLUTION.key.get_reference(phrase="solved")} AGAIN

So the {SUBPROBLEM.key.get_reference(phrase="subproblems")} "find F(3)", "find F(2)", and "find F(1)" are each 
{SOLUTION.key.get_reference(phrase="solved")} more than once — they overlap across separate {BRANCH.key.get_reference(phrase="branches")} of the
{RECURSION.key.get_reference(phrase="recursion")}.

:::question
`F(5)` requires `F(3)` on two separate {BRANCH.key.get_reference(phrase="branches")}. Which option describes these {SUBPROBLEM.key.get_reference(phrase="subproblems")}?
- A) When each {SUBPROBLEM.key.get_reference(phrase="subproblem")} is {SOLUTION.key.get_reference(phrase="solved")} once
- B) When it can be broken down into smaller {SUBPROBLEM.key.get_reference(phrase="subproblems")} that are reused several times
- C) When it has no {SUBPROBLEM.key.get_reference(phrase="subproblems")}
- D) When it cannot be broken down
Correct: B
:::
"""


OVERLAPPING_SUBPROBLEMS = _OverlappingSubProblems(
    key=DefinitionKey(
        name="overlapping_subproblems",
        field=FieldName.MATHEMATICS,
    )
)

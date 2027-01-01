from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.branch import BRANCH
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.constraint import CONSTRAINT
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.problem_space import PROBLEM_SPACE
from definit_db.data.field.mathematics.recursion import RECURSION
from definit_db.data.field.mathematics.solution import SOLUTION


class _Backtracking(Definition):
    forms = (
        "backtrack",
        "backtracks",
    )

    plain_mentions = ("tries",)

    def _get_content(self) -> str:
        return f"""
Backtracking is an {ALGORITHM.key.get_reference(phrase="algorithmic")} technique that explores a
{PROBLEM_SPACE.key.get_reference(phrase="problem space")} by building a partial
{SOLUTION.key.get_reference(phrase="solution")} step by step. When the partial
{SOLUTION.key.get_reference(phrase="solution")} violates a {CONSTRAINT.key.get_reference(phrase="constraint")} or cannot
lead to a valid {SOLUTION.key.get_reference(phrase="solution")}, the {ALGORITHM.key.get_reference(phrase="algorithm")}
abandons that {BRANCH.key.get_reference(phrase="branch")} and tries another choice. It is commonly implemented with
{RECURSION.key.get_reference()}.

---

{SOLUTION.key.get_reference(phrase="Solving")} the eight-queens {PROBLEM.key.get_reference(phrase="problem")}, placing eight queens on a chessboard so that
no two share a row, column, or diagonal,
illustrates backtracking: a queen is placed in each column in turn, and if a placement violates the row, column, or
diagonal {CONSTRAINT.key.get_reference()}, that row is skipped and the next row in the same column is tried. When no row
in a column works, the {ALGORITHM.key.get_reference(phrase="algorithm")} backtracks to the previous column and tries its
next row, continuing until a full {SOLUTION.key.get_reference()} is found or every possibility has been
tried.

:::question
How does backtracking explore a {PROBLEM_SPACE.key.get_reference(phrase="problem space")}?
- A) By trying every candidate exhaustively
- B) By building a partial {SOLUTION.key.get_reference(phrase="solution")} step by step and abandoning a {BRANCH.key.get_reference(phrase="branch")} when it violates a {CONSTRAINT.key.get_reference(phrase="constraint")} or cannot lead to a valid {SOLUTION.key.get_reference(phrase="solution")}
- C) By guessing randomly
- D) By {SOLUTION.key.get_reference(phrase="solving")} only the first {PROBLEM.key.get_reference(phrase="problem")}
Correct: B
:::
"""


BACKTRACKING = _Backtracking(
    key=DefinitionKey(
        name="backtracking",
        field=FieldName.MATHEMATICS,
    )
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.solution import SOLUTION


class _Subproblem(Definition):
    forms = ("subproblems",)

    plain_mentions = (
        "context",
        "solving",
    )

    def _get_content(self) -> str:
        return f"""
A smaller, more manageable {PROBLEM.key.get_reference(phrase="problem")} derived from a larger
{PROBLEM.key.get_reference(phrase="problem")}, often used in the context of
{PROBLEM.key.get_reference(phrase="problem")}-solving and the design of
{ALGORITHM.key.get_reference(phrase="algorithms")}.

---

The {PROBLEM.key.get_reference(phrase="problem")} "add the numbers "2", "3",
and "4"" can be broken into the subproblem "add "2" and "3"", whose {RESULT.key.get_reference(phrase="result")} "5"
is then combined with "4" to {SOLUTION.key.get_reference(phrase="solve")} 
the original {PROBLEM.key.get_reference(phrase="problem")}.

:::question
The {PROBLEM.key.get_reference(phrase="problem")} of adding 1, 2, and 3 is split so that adding 1 and 2 is {SOLUTION.key.get_reference(phrase="solved")} first, then combined with 3. Which option best classifies adding 1 and 2?
- A) The original {PROBLEM.key.get_reference(phrase="problem")}
- B) A {RESULT.key.get_reference(phrase="result")} of the original {PROBLEM.key.get_reference(phrase="problem")}
- C) A smaller {PROBLEM.key.get_reference(phrase="problem")} derived from a larger one
- D) An {ALGORITHM.key.get_reference(phrase="algorithm")}
Correct: C
:::
"""


SUBPROBLEM = _Subproblem(
    key=DefinitionKey(
        name="subproblem",
        field=FieldName.MATHEMATICS,
    )
)

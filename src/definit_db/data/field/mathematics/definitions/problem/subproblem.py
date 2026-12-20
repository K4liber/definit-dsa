from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT
from definit_db.data.field.mathematics.definitions.problem.problem import PROBLEM
from definit_db.data.field.mathematics.definitions.problem.solution import SOLUTION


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

The {PROBLEM.key.get_reference(phrase="problem")} "add the {NUMBER.key.get_reference(phrase="numbers")} "2", "3", 
and "4"" can be broken into the subproblem "add "2" and "3"", whose {RESULT.key.get_reference(phrase="result")} "5"
is then combined with "4" to {SOLUTION.key.get_reference(phrase="solve")} 
the original {PROBLEM.key.get_reference(phrase="problem")}.
"""


SUBPROBLEM = _Subproblem(
    key=DefinitionKey(
        name="subproblem",
        field=FieldName.MATHEMATICS,
    )
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.domain import DOMAIN
from definit_db.data.field.mathematics.optimal_solution import OPTIMAL_SOLUTION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.set import SET
from definit_db.data.field.mathematics.solution import SOLUTION


class _ProblemSpace(Definition):
    forms = ("problem spaces",)

    def _get_content(self) -> str:
        return f"""
The {SET.key.get_reference()} of all possible candidates for 
{SOLUTION.key.get_reference("solutions")} to a {PROBLEM.key.get_reference()}. It represents the entire 
{DOMAIN.key.get_reference()} that must be searched through to find a valid or 
{OPTIMAL_SOLUTION.key.get_reference("optimal solution")}.

---

For the {PROBLEM.key.get_reference()} "choose an even number from "2", "4", "5", and
"7"", the problem space is the {SET.key.get_reference()} containing "2", "4", "5", and "7" — every candidate that 
must be examined. Inspecting each one shows that "2" and "4" are the valid 
{SOLUTION.key.get_reference("solutions")}.

:::question
For the {PROBLEM.key.get_reference(phrase="problem")} "choose an odd number from 3, 6, 9, and 10", what is the problem space?
- A) {{3, 9}}
- B) {{3, 6, 9, 10}}
- C) {{3}}
- D) The empty {SET.key.get_reference(phrase="set")}
Correct: B
:::
"""


PROBLEM_SPACE = _ProblemSpace(
    DefinitionKey(name="problem space", field=FieldName.MATHEMATICS),
    aliases=["search space"],
)

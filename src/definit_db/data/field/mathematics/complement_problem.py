from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.criterion import CRITERION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.problem import PROBLEM


class _ComplementProblem(Definition):
    forms = ("complement",)

    def _get_content(self) -> str:
        return f"""
The complement problem of a decision {PROBLEM.key.get_reference()} is obtained by swapping its "yes" and "no" answers:
for any given {INPUT_DATA.key.get_reference("input")}, the complement answers "no" exactly when the original answers
"yes", and "yes" exactly when the original answers "no". It inverts the acceptance
{CRITERION.key.get_reference("criteria")} while keeping the same {INPUT_DATA.key.get_reference(phrase="input")}
structure.

---

The decision {PROBLEM.key.get_reference()} "Is this number even?" has the complement
problem "Is this number odd?". For the
{INPUT_DATA.key.get_reference(phrase="input")} "4" the original answers "yes" while the complement answers "no"; for the
{INPUT_DATA.key.get_reference(phrase="input")} "3" the two answers are reversed.

:::question
A decision {PROBLEM.key.get_reference(phrase="problem")} asks "Is this number greater than 10?" What is its complement {PROBLEM.key.get_reference(phrase="problem")}?
- A) Is this number greater than 10?
- B) Is this number less than 10?
- C) Is this number less than or equal to 10?
- D) Is this number equal to 10?
Correct: C
:::
"""


COMPLEMENT_PROBLEM = _ComplementProblem(DefinitionKey(name="complement problem", field=FieldName.MATHEMATICS))

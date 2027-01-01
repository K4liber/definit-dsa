from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.reduction import REDUCTION
from definit_db.data.field.mathematics.solution import SOLUTION


class _BaseCase(Definition):
    forms = ("base cases",)

    def _get_content(self) -> str:
        return f"""
The simplest {INPUT_DATA.key.get_reference(phrase="instance")} of the {PROBLEM.key.get_reference()}, which can be 
{SOLUTION.key.get_reference("solved")} directly without further {REDUCTION.key.get_reference()}.

---

In the {PROBLEM.key.get_reference()} of finding the oldest person among a group of people, the base case is
a {REDUCTION.key.get_reference(phrase="reduction")} to comparing the ages of two people.

:::question
In this example, what is the base case?
- A) The largest {INPUT_DATA.key.get_reference(phrase="instance")}
- B) The simplest {INPUT_DATA.key.get_reference(phrase="instance")}, which can be {SOLUTION.key.get_reference(phrase="solved")} directly without further {REDUCTION.key.get_reference(phrase="reduction")}
- C) The final {SOLUTION.key.get_reference(phrase="solution")}
- D) An impossible {INPUT_DATA.key.get_reference(phrase="instance")}
Correct: B
:::
"""


BASE_CASE = _BaseCase(
    key=DefinitionKey(
        name="base_case",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("base condition", "base step"),
)

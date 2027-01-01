from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.information import INFORMATION


class _Computing(Definition):
    def _get_content(self) -> str:
        return f"""
Computing is the field concerned with {COMPUTER.key.get_reference(phrase="computers")} and what they can do: how
{DATA.key.get_reference()} is represented and how {INFORMATION.key.get_reference()} is shared, and how
{ALGORITHM.key.get_reference(phrase="algorithms")} handle questions step by step.

---

Finding a faster way to arrange names, proving that some questions have no step-by-step answer, and designing
better ways to keep values are all part of computing.

:::question
Which of these is not part of computing?
- A) Finding a faster way to arrange names
- B) Proving that some questions have no step-by-step answer
- C) Designing better ways to keep values
- D) Rolling a die
Correct: D
:::
"""


COMPUTING = _Computing(
    key=DefinitionKey(
        name="computing",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

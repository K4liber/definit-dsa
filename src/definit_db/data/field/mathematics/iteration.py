from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Iteration(Definition):
    forms = (
        "iterates",
        "iterating",
        "iterations",
        "iteratively",
        "passes",
        "passed",
        "passing",
    )

    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
A single execution of a {SEQUENCE.key.get_reference()} of 
{INSTRUCTION.key.get_reference("instructions")}, performed once each time a repetitive process repeats.

---

Counting from 1 to 3 takes three iterations: one
{INSTRUCTION.key.get_reference("instruction")} carried out for each number.

:::question
An {INSTRUCTION.key.get_reference(phrase="instruction")} is carried out once for each even number from 2 through 10. How many times is it carried out?
- A) 4
- B) 5
- C) 6
- D) 10
Correct: B
:::
"""


ITERATION = _Iteration(
    key=DefinitionKey(
        name="iteration",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["pass"],
)

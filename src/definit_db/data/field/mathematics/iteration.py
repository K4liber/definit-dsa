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
In this example, what are the three single executions?
- A) Additions
- B) {PROBLEM.key.get_reference(phrase="Problems")}
- C) Iterations
- D) {INSTRUCTION.key.get_reference(phrase="Instructions")}
Correct: C
:::
"""


ITERATION = _Iteration(
    key=DefinitionKey(
        name="iteration",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["pass"],
)

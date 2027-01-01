from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Program(Definition):
    forms = (
        "programs",
        "software",
        "programming",
    )

    def _get_content(self) -> str:
        return f"""
A {SEQUENCE.key.get_reference()} of {INSTRUCTION.key.get_reference("instructions")} that 
a {COMPUTER.key.get_reference()} can execute to perform a specific task. A program defines the 
{OPERATION.key.get_reference("operations")} that should be carried out and the
{ORDER.key.get_reference(phrase="order")} in which they should be executed.

---

A program that {COMPUTATION.key.get_reference(phrase="computes")} the average of exam scores implements an {ALGORITHM.key.get_reference()} as a concrete
{SEQUENCE.key.get_reference(phrase="sequence")} of {INSTRUCTION.key.get_reference(phrase="instructions")}: read each
score, add them, then divide by the count. The same {ALGORITHM.key.get_reference(phrase="algorithm")} can be expressed
by many
different programs.

:::question
A concrete {SEQUENCE.key.get_reference(phrase="sequence")} of {INSTRUCTION.key.get_reference(phrase="instructions")} reads scores, adds them, and divides by the count. Which option best classifies this {SEQUENCE.key.get_reference(phrase="sequence")}?
- A) A physical component of a {COMPUTER.key.get_reference(phrase="computer")}
- B) A {SEQUENCE.key.get_reference(phrase="sequence")} of {INSTRUCTION.key.get_reference(phrase="instructions")} that a {COMPUTER.key.get_reference(phrase="computer")} can execute to perform a specific task
- C) A {DATA.key.get_reference(phrase="data")} value
- D) A user
Correct: B
:::
"""


PROGRAM = _Program(
    DefinitionKey(name="program", field=FieldName.COMPUTER_SCIENCE),
    aliases=["computer program"],
)

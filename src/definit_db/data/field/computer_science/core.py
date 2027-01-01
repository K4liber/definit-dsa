from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.parallelism import PARALLELISM
from definit_db.data.field.computer_science.processor import PROCESSOR
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION


class _Core(Definition):
    forms = ("cores",)

    plain_mentions = (
        "decoding",
        "processing",
        "stream",
        "unit",
    )

    def _get_content(self) -> str:
        return f"""
An independent processing unit within a {PROCESSOR.key.get_reference()} that can execute
{INSTRUCTION.key.get_reference("instructions")} and perform {OPERATION.key.get_reference("operations")} independently of
other cores. Modern {PROCESSOR.key.get_reference(phrase="processors")} often contain multiple cores, enabling them to
execute multiple tasks simultaneously, which is essential for
{PARALLELISM.key.get_reference(phrase="parallel computing")}.

---

A quad-core {PROCESSOR.key.get_reference(phrase="processor")} has four cores, each running its own stream of
{INSTRUCTION.key.get_reference(phrase="instructions")}. While one core renders video frames for a
{PROGRAM.key.get_reference()}, the other three can handle audio decoding, network
{INPUT_DATA.key.get_reference(phrase="input")}, and user interface updates —
all at the same time, with each core unaware of the others' work.

:::question
What is a core?
- A) A whole {COMPUTER.key.get_reference(phrase="computer")}
- B) A {PROGRAM.key.get_reference(phrase="program")}
- C) A user screen
- D) An independent processing unit within a {PROCESSOR.key.get_reference(phrase="processor")} that can execute {INSTRUCTION.key.get_reference(phrase="instructions")} independently of other cores
Correct: D
:::
"""


CORE = _Core(
    DefinitionKey(name="core", field=FieldName.COMPUTER_SCIENCE),
    aliases=("CPU core", "processor core"),
)

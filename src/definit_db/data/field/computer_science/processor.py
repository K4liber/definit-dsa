from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.disk import DISK
from definit_db.data.field.computer_science.hardware import HARDWARE
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.result import RESULT


class _Processor(Definition):
    forms = ("processors",)

    plain_mentions = ("cycle",)

    def _get_content(self) -> str:
        return f"""
A {HARDWARE.key.get_reference()} component of a {COMPUTER.key.get_reference()} 
that executes {INSTRUCTION.key.get_reference("instructions")} and performs {OPERATION.key.get_reference("operations")} 
on {DATA.key.get_reference(phrase="data")}. It is the central component responsible for carrying out the 
{COMPUTATION.key.get_reference(phrase="computational")} 
tasks defined by {PROGRAM.key.get_reference("programs")}.

---

When a {PROGRAM.key.get_reference(phrase="program")} instructs the processor to add two
numbers, the processor fetches the
{INSTRUCTION.key.get_reference(phrase="instruction")}, reads the two {INPUT_DATA.key.get_reference(phrase="input")}
values from {COMPUTER_MEMORY.key.get_reference(phrase="memory")}, executes the addition, and writes the
{RESULT.key.get_reference(phrase="result")} back —
repeating this cycle millions of times per second to run an entire {PROGRAM.key.get_reference(phrase="program")}
containing thousands of {INSTRUCTION.key.get_reference(phrase="instructions")}.

:::question
In this example, what kind of {HARDWARE.key.get_reference(phrase="hardware")} component performs the addition?
- A) The {DISK.key.get_reference(phrase="disk")}
- B) The processor
- C) The keyboard
- D) The monitor
Correct: B
:::
"""


PROCESSOR = _Processor(
    DefinitionKey(name="processor", field=FieldName.COMPUTER_SCIENCE),
    aliases=["CPU", "central processing unit"],
)

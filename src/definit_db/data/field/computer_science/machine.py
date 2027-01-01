from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.computing import COMPUTING
from definit_db.data.field.computer_science.hardware import HARDWARE
from definit_db.data.field.computer_science.processor import PROCESSOR
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.instruction import INSTRUCTION


class _Machine(Definition):
    forms = ("machines",)

    def _get_content(self) -> str:
        return f"""
In {COMPUTING.key.get_reference(phrase="computing")}, a machine is a physical or virtual {COMPUTER.key.get_reference(phrase="computer")}
that can run {PROGRAM.key.get_reference(phrase="programs")} and perform 
{COMPUTATION.key.get_reference(phrase="computation")}.

---

A laptop is a physical machine: its {HARDWARE.key.get_reference(phrase="hardware")} components, including a
{PROCESSOR.key.get_reference(phrase="processor")} that executes {INSTRUCTION.key.get_reference(phrase="instructions")},
work together to run {PROGRAM.key.get_reference(phrase="programs")}. A virtual machine is also a machine, but it is
implemented in {PROGRAM.key.get_reference(phrase="software")} that emulates physical {HARDWARE.key.get_reference(phrase="hardware")}, so
{PROGRAM.key.get_reference(phrase="programs")} run on it as if it were real
{HARDWARE.key.get_reference(phrase="hardware")}.

:::question
A {COMPUTER.key.get_reference(phrase="computer")} runs {PROGRAM.key.get_reference(phrase="programs")} directly on its {HARDWARE.key.get_reference(phrase="hardware")}. Is it a physical or virtual machine?
- A) Physical, because {PROGRAM.key.get_reference(phrase="programs")} use {HARDWARE.key.get_reference(phrase="hardware")} directly
- B) Virtual, because {PROGRAM.key.get_reference(phrase="programs")} use {HARDWARE.key.get_reference(phrase="hardware")} directly
- C) Both
- D) Neither
Correct: A
:::
"""


MACHINE = _Machine(
    key=DefinitionKey(
        name="machine",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["computing machine"],
)

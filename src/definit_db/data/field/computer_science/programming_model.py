from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.hardware import HARDWARE
from definit_db.data.field.computer_science.machine import MACHINE
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.output import OUTPUT


class _ProgrammingModel(Definition):
    plain_mentions = ("model",)

    def _get_content(self) -> str:
        return f"""
An abstraction that describes how {PROGRAM.key.get_reference(phrase="programs")} are structured and how
{OPERATION.key.get_reference(phrase="operations")} within them are organized and coordinated. A programming model
defines a consistent way to express {COMPUTATION.key.get_reference()} so that the same
{PROGRAM.key.get_reference(phrase="program")} can be carried out in a particular manner, such as stage by stage or
across many {MACHINE.key.get_reference(phrase="machines")}.

---

A programming model might express every {COMPUTATION.key.get_reference(phrase="computation")} as a series of stages,
where each stage takes the {OUTPUT.key.get_reference(phrase="output")} of the previous one as its
{INPUT_DATA.key.get_reference(phrase="input")}. A
programmer writes each stage as a small {PROGRAM.key.get_reference(phrase="program")}, and the model guarantees that the
stages are connected and scheduled in the right {ORDER.key.get_reference(phrase="order")}. This lets the programmer
focus on what each stage does without
managing the details of how {DATA.key.get_reference(phrase="data")} moves between them.

:::question
In a programming model, stage 2 takes the {OUTPUT.key.get_reference(phrase="output")} of stage 1 as {INPUT_DATA.key.get_reference(phrase="input")}. If stage 1 produces no {OUTPUT.key.get_reference(phrase="output")} for stage 2, what happens?
- A) Stage 2 lacks the required {INPUT_DATA.key.get_reference(phrase="input")}
- B) The {COMPUTER.key.get_reference(phrase="computer")} changes {HARDWARE.key.get_reference(phrase="hardware")}
- C) A new language is needed
- D) The physical {MACHINE.key.get_reference(phrase="machine")} is not involved
Correct: A
:::
"""


PROGRAMMING_MODEL = _ProgrammingModel(
    key=DefinitionKey(
        name="programming model",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["computational model"],
)

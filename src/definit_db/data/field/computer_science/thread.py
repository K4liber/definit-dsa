from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.code import CODE
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.concurrency import CONCURRENCY
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.process import PROCESS
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.resources import RESOURCES


class _Thread(Definition):
    forms = ("threads",)

    plain_mentions = ("unit",)

    def _get_content(self) -> str:
        return f"""
A unit of execution within a {PROCESS.key.get_reference(phrase="process")}.

Threads within the same {PROCESS.key.get_reference(phrase="process")} typically share
{COMPUTER_MEMORY.key.get_reference(phrase="memory")} and {RESOURCES.key.get_reference(phrase="resources")}, but can
run different
{OPERATION.key.get_reference(phrase="operations")}.

---

A {PROCESS.key.get_reference(phrase="process")} that handles a long
{COMPUTATION.key.get_reference(phrase="computation")} while still accepting user
{INPUT_DATA.key.get_reference(phrase="input")} can split the work across two threads: one performs the
{COMPUTATION.key.get_reference(phrase="computation")}, the other listens for
{INPUT_DATA.key.get_reference(phrase="input")}. Because they belong to the same
{PROCESS.key.get_reference(phrase="process")} they share {COMPUTER_MEMORY.key.get_reference(phrase="memory")}, and
because they run as separate threads the {PROGRAM.key.get_reference(phrase="program")} achieves
{CONCURRENCY.key.get_reference(phrase="concurrency")} without starting a second
{PROCESS.key.get_reference(phrase="process")}.

:::question
Two threads belong to the same {PROCESS.key.get_reference(phrase="process")} and run different {OPERATION.key.get_reference(phrase="operations")}. Which option describes what they typically share?
- A) Memory and {RESOURCES.key.get_reference(phrase="resources")}, while being able to run different {OPERATION.key.get_reference(phrase="operations")}
- B) Nothing
- C) Only {CODE.key.get_reference(phrase="code")}
- D) Separate memory regions
Correct: A
:::
"""


THREAD = _Thread(
    key=DefinitionKey(
        name="thread",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.code import CODE
from definit_db.data.field.computer_science.computational_state import COMPUTATIONAL_STATE
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.disk import DISK
from definit_db.data.field.computer_science.operating_system import OPERATING_SYSTEM
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.storage import STORAGE


class _Process(Definition):
    forms = (
        "processes",
        "processed",
        "processing",
    )

    plain_mentions = ("instance",)

    def _get_content(self) -> str:
        return f"""
An instance of a {PROGRAM.key.get_reference(phrase="program")}
that is being executed by the {OPERATING_SYSTEM.key.get_reference(phrase="operating system")}. When launched, a
process receives its own region of {COMPUTER_MEMORY.key.get_reference(phrase="memory")} for its 
{CODE.key.get_reference(phrase="code")} and {DATA.key.get_reference(phrase="data")}.

---

A {PROGRAM.key.get_reference(phrase="program")} is static {CODE.key.get_reference(phrase="code")} {STORAGE.key.get_reference(phrase="stored")} on a
{DISK.key.get_reference(phrase="disk")}, while a process is that {PROGRAM.key.get_reference(phrase="program")} in
motion. Running the same {PROGRAM.key.get_reference(phrase="program")} twice creates two processes, each with its own
{COMPUTER_MEMORY.key.get_reference(phrase="memory")} and {COMPUTATIONAL_STATE.key.get_reference(phrase="state")},
even though both came from the same
{PROGRAM.key.get_reference(phrase="program")}.

:::question
If the same {PROGRAM.key.get_reference(phrase="program")} is run three times, what is created?
- A) One process shared by all runs
- B) Three processes, each with its own {COMPUTER_MEMORY.key.get_reference(phrase="memory")} and {COMPUTATIONAL_STATE.key.get_reference(phrase="state")}
- C) Three {PROGRAM.key.get_reference(phrase="programs")}
- D) No process
Correct: B
:::
"""


PROCESS = _Process(
    key=DefinitionKey(
        name="process",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

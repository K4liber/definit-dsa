from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.instruction import INSTRUCTION


class _Hardware(Definition):
    plain_mentions = (
        "keys",
        "process",
        "refers",
        "type",
    )

    def _get_content(self) -> str:
        return f"""
hardware refers to the physical, tangible components of a {COMPUTER.key.get_reference()} —
the parts that can be touched. Hardware is contrasted with
{PROGRAM.key.get_reference(phrase="programs")} ({PROGRAM.key.get_reference(phrase="software")}), which are the intangible
{INSTRUCTION.key.get_reference(phrase="instructions")} the hardware executes to process 
{DATA.key.get_reference(phrase="data")}.

---

A keyboard is hardware: a physical device with keys that lets a user type {INFORMATION.key.get_reference()}
into the {COMPUTER.key.get_reference(phrase="computer")}.

:::question
A keyboard and the {INSTRUCTION.key.get_reference(phrase="instructions")} it helps enter differ in what way?
- A) Because it runs {PROGRAM.key.get_reference(phrase="programs")}
- B) Because it is a physical, tangible component of a {COMPUTER.key.get_reference(phrase="computer")}, unlike the intangible {INSTRUCTION.key.get_reference(phrase="instructions")} it helps enter
- C) Because it {STORAGE.key.get_reference(phrase="stores")} {DATA.key.get_reference(phrase="data")} permanently
- D) Because it is intangible
Correct: B
:::
"""


HARDWARE = _Hardware(DefinitionKey(name="hardware", field=FieldName.COMPUTER_SCIENCE))

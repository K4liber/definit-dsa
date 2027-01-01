from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.array import ARRAY
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.processor import PROCESSOR
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.constant import CONSTANT
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.item import ITEM


class _RandomAccessMemory(Definition):
    plain_mentions = ("type",)

    def _get_content(self) -> str:
        return f"""
A type of {COMPUTER_MEMORY.key.get_reference(phrase="computer memory")} that allows {DATA.key.get_reference()} to be read or written in almost
the same amount of time regardless of the physical location of the {DATA.key.get_reference(phrase="data")} within the
{COMPUTER_MEMORY.key.get_reference(phrase="memory")}. This enables fast access to any
{COMPUTER_MEMORY.key.get_reference(phrase="memory")} location, making it suitable for {STORAGE.key.get_reference(phrase="storing")}
{DATA.key.get_reference(phrase="data")} that needs to be quickly accessed and modified during
{PROGRAM.key.get_reference()} execution.

---

When a {PROCESSOR.key.get_reference()} reads {ITEM.key.get_reference(phrase="element")} 5 of a
million-{ITEM.key.get_reference(phrase="element")} {ARRAY.key.get_reference()}, it reaches that location just as fast as
{ITEM.key.get_reference(phrase="element")} 0 - there is no need to scan through the preceding
{ITEM.key.get_reference(phrase="elements")} first. This {CONSTANT.key.get_reference(phrase="constant")}-time access
is what lets
{PROGRAM.key.get_reference(phrase="programs")} {INDEX.key.get_reference(phrase="index")} into
{ARRAY.key.get_reference(phrase="arrays")} and other
{DATA_STRUCTURE.key.get_reference(phrase="data structures")} without slowdown.

:::question
What makes random access memory suitable for {DATA.key.get_reference(phrase="data")} that needs quick access during {PROGRAM.key.get_reference(phrase="program")} execution?
- A) It is the slowest memory
- B) {DATA.key.get_reference(phrase="Data")} can be read or written in almost the same time regardless of its physical location within the {COMPUTER_MEMORY.key.get_reference(phrase="memory")}
- C) It retains {DATA.key.get_reference(phrase="data")} without electricity
- D) It {STORAGE.key.get_reference(phrase="stores")} only {INSTRUCTION.key.get_reference(phrase="instructions")}
Correct: B
:::
"""


RANDOM_ACCESS_MEMORY = _RandomAccessMemory(
    DefinitionKey(name="random access memory", field=FieldName.COMPUTER_SCIENCE),
    aliases=["RAM"],
)

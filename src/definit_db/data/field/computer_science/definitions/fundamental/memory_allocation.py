from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.computer_science.definitions.fundamental.operation import OPERATION
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.computer_science.definitions.fundamental.storage import STORAGE
from definit_db.data.field.computer_science.definitions.fundamental.variable import VARIABLE
from definit_db.data.field.mathematics.definitions.fundamental.information import INFORMATION
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER


class _MemoryAllocation(Definition):
    forms = (
        "allocated",
        "memory allocations",
        "allocate",
        "allocates",
        "allocating",
    )

    def _get_content(self) -> str:
        return f"""
The {OPERATION.key.get_reference()} of assigning a block of {COMPUTER_MEMORY.key.get_reference(phrase="computer memory")} to {STORAGE.key.get_reference(phrase="store")}
{DATA.key.get_reference()} for use by a {PROGRAM.key.get_reference()}. It determines where and how much
{COMPUTER_MEMORY.key.get_reference(phrase="memory")} is reserved for {STORAGE.key.get_reference(phrase="storing")} {INFORMATION.key.get_reference()} during
{PROGRAM.key.get_reference(phrase="program")}
execution.

---

For example, when a {PROGRAM.key.get_reference("program")} needs to {STORAGE.key.get_reference(phrase="store")} a {NUMBER.key.get_reference()} for later use,
a region of {COMPUTER_MEMORY.key.get_reference("memory")} is reserved, sized to hold that value, and associated with a
{VARIABLE.key.get_reference()}. Once the {STORAGE.key.get_reference(phrase="stored")} {DATA.key.get_reference(phrase="data")} is no longer needed, the
reserved region can be released so the {COMPUTER_MEMORY.key.get_reference(phrase="memory")} is available for later use.
"""


MEMORY_ALLOCATION = _MemoryAllocation(
    DefinitionKey(name="memory allocation", field=FieldName.COMPUTER_SCIENCE),
    aliases=["allocating memory"],
)

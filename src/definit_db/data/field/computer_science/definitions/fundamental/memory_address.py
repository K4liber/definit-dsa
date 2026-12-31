from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.byte import BYTE
from definit_db.data.field.computer_science.definitions.fundamental.computer_memory import COMPUTER_MEMORY


class _MemoryAddress(Definition):
    forms = ("address", "addresses", "memory addresses")

    def _get_content(self) -> str:
        return f"""
A memory address is a number that identifies a location in
{COMPUTER_MEMORY.key.get_reference(phrase="computer memory")}.

---

If a {BYTE.key.get_reference(phrase="byte")} is at address 100 and the next
{BYTE.key.get_reference(phrase="byte")} is at address 101, the two addresses identify different locations.
"""


MEMORY_ADDRESS = _MemoryAddress(
    key=DefinitionKey(name="memory address", field=FieldName.COMPUTER_SCIENCE),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.computer_science.definitions.fundamental.deallocation import DEALLOCATION
from definit_db.data.field.computer_science.definitions.fundamental.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.definitions.fundamental.pointer import POINTER
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER


class _HeapMemory(Definition):
    plain_mentions = (
        "heap",
        "runtime",
    )

    def _get_content(self) -> str:
        return f"""
A region of {COMPUTER_MEMORY.key.get_reference(phrase="computer memory")} used for dynamic 
{MEMORY_ALLOCATION.key.get_reference(phrase="memory allocation")} during {PROGRAM.key.get_reference()} execution. It allows 
{DATA.key.get_reference()} to be {MEMORY_ALLOCATION.key.get_reference(phrase="allocated")} and {DEALLOCATION.key.get_reference(phrase="deallocated")} at runtime as 
needed. The heap is flexible: memory blocks can be {MEMORY_ALLOCATION.key.get_reference(phrase="allocated")} in any {ORDER.key.get_reference(phrase="order")} and
{DEALLOCATION.key.get_reference(phrase="freed")} in any {ORDER.key.get_reference(phrase="order")}.

---

For example, when a {PROGRAM.key.get_reference()} creates {DATA.key.get_reference(phrase="data")} whose size or lifetime
is not known in advance, that {DATA.key.get_reference(phrase="data")} is placed on the heap. The
{PROGRAM.key.get_reference()} receives a {POINTER.key.get_reference()} to the {MEMORY_ALLOCATION.key.get_reference(phrase="allocated")} block and can access it for as
long as needed, {DEALLOCATION.key.get_reference(phrase="freeing")} the block only when the
{DATA.key.get_reference(phrase="data")} is no longer required.
"""


HEAP_MEMORY = _HeapMemory(DefinitionKey(name="heap memory", field=FieldName.COMPUTER_SCIENCE))

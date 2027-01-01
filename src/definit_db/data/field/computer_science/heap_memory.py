from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.deallocation import DEALLOCATION
from definit_db.data.field.computer_science.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.pointer import POINTER
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.mathematics.order import ORDER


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

:::question
Block A is {DEALLOCATION.key.get_reference(phrase="freed")} before block B, although B was {MEMORY_ALLOCATION.key.get_reference(phrase="allocated")} before A. Which option describes whether this is allowed?
- A) No, they must follow a fixed {ORDER.key.get_reference(phrase="order")}
- B) Yes, they can be {MEMORY_ALLOCATION.key.get_reference(phrase="allocated")} and {DEALLOCATION.key.get_reference(phrase="freed")} in any {ORDER.key.get_reference(phrase="order")}
- C) It cannot be {DEALLOCATION.key.get_reference(phrase="deallocated")}
- D) It is not {COMPUTER_MEMORY.key.get_reference(phrase="computer memory")}
Correct: B
:::
"""


HEAP_MEMORY = _HeapMemory(DefinitionKey(name="heap memory", field=FieldName.COMPUTER_SCIENCE))

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.deallocation import DEALLOCATION
from definit_db.data.field.computer_science.heap_memory import HEAP_MEMORY
from definit_db.data.field.computer_science.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.stack_memory import STACK_MEMORY
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.call import CALL
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.function import FUNCTION


class _MemoryManagement(Definition):
    plain_mentions = ("balanced",)

    def _get_content(self) -> str:
        return f"""
The {OPERATION.key.get_reference()} of controlling how a {PROGRAM.key.get_reference()} 
uses {COMPUTER_MEMORY.key.get_reference(phrase="computer memory")}.

It includes when and how {COMPUTER_MEMORY.key.get_reference("memory")} is
{MEMORY_ALLOCATION.key.get_reference(phrase="allocated")} and 
{DEALLOCATION.key.get_reference(phrase="freed")}, and aims to use memory 
{EFFICIENCY.key.get_reference(phrase="efficiently")} and safely.

---

For example, a {PROGRAM.key.get_reference(phrase="program")} typically relies on two regions with different rules: the
{STACK_MEMORY.key.get_reference(phrase="stack memory")} is managed automatically (memory is claimed when a
{FUNCTION.key.get_reference(phrase="function")} is {CALL.key.get_reference(phrase="called")} and released when it returns), while the
{HEAP_MEMORY.key.get_reference(phrase="heap memory")} is managed explicitly by the {PROGRAM.key.get_reference(phrase="program")}, which must
request blocks and later release them. Good memory management keeps each region balanced so the
{PROGRAM.key.get_reference(phrase="program")} neither runs out of memory nor holds on to memory it no longer needs.

:::question
A {PROGRAM.key.get_reference(phrase="program")} requests a block when needed and later returns it for future use. Which option describes what memory management controls?
- A) How {DATA.key.get_reference(phrase="data")} is {STORAGE.key.get_reference(phrase="stored")}
- B) How a {PROGRAM.key.get_reference(phrase="program")} uses {COMPUTER_MEMORY.key.get_reference(phrase="computer memory")}: when and how memory is {MEMORY_ALLOCATION.key.get_reference(phrase="allocated")} and {DEALLOCATION.key.get_reference(phrase="freed")}
- C) How {PROGRAM.key.get_reference(phrase="programs")} are written
- D) How {STACK_MEMORY.key.get_reference(phrase="stack memory")} and {HEAP_MEMORY.key.get_reference(phrase="heap memory")} differ
Correct: B
:::
"""


MEMORY_MANAGEMENT = _MemoryManagement(
    key=DefinitionKey(
        name="memory management",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

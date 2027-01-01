from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.deallocation import DEALLOCATION
from definit_db.data.field.computer_science.disk import DISK
from definit_db.data.field.computer_science.heap_memory import HEAP_MEMORY
from definit_db.data.field.computer_science.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.loop import LOOP


class _HeapOverflow(Definition):
    plain_mentions = ("heap",)

    def _get_content(self) -> str:
        return f"""
Heap overflow occurs when a {PROGRAM.key.get_reference()} attempts to use more {HEAP_MEMORY.key.get_reference(phrase="heap memory")} than is
available. This typically happens when too much dynamic {MEMORY_ALLOCATION.key.get_reference(phrase="memory allocation")} occurs without proper
{DEALLOCATION.key.get_reference()}, or when attempting to {MEMORY_ALLOCATION.key.get_reference(phrase="allocate")} a very large amount of
{COMPUTER_MEMORY.key.get_reference(phrase="computer memory")} at once. When heap overflow occurs, the
{PROGRAM.key.get_reference(phrase="program")} may fail to {MEMORY_ALLOCATION.key.get_reference(phrase="allocate")} {COMPUTER_MEMORY.key.get_reference(phrase="memory")}
and typically terminates with an error.

---

For example, a {PROGRAM.key.get_reference(phrase="program")} that {MEMORY_ALLOCATION.key.get_reference(phrase="allocates")}
{COMPUTER_MEMORY.key.get_reference(phrase="memory")} inside a {LOOP.key.get_reference()} without ever
{DEALLOCATION.key.get_reference(phrase="freeing")} it gradually fills the heap. After enough
{ITERATION.key.get_reference("iterations")}, the next allocation cannot find a {DEALLOCATION.key.get_reference(phrase="free")} block large enough, so it fails; the
{PROGRAM.key.get_reference(phrase="program")} must then either handle the failure or terminate.

:::question
A {LOOP.key.get_reference(phrase="loop")} {MEMORY_ALLOCATION.key.get_reference(phrase="allocates")} a block on each {ITERATION.key.get_reference(phrase="iteration")} without {DEALLOCATION.key.get_reference(phrase="freeing")} any. Which option predicts what can eventually happen?
- A) Too much unused {DISK.key.get_reference(phrase="disk")} capacity
- B) A fast network
- C) Too few open files
- D) Too much dynamic {MEMORY_ALLOCATION.key.get_reference(phrase="memory allocation")} without proper {DEALLOCATION.key.get_reference(phrase="deallocation")}
Correct: D
:::
"""


HEAP_OVERFLOW = _HeapOverflow(DefinitionKey(name="heap overflow", field=FieldName.COMPUTER_SCIENCE))

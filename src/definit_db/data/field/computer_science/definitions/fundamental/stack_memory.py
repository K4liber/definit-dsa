from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.computer_science.definitions.fundamental.deallocation import DEALLOCATION
from definit_db.data.field.computer_science.definitions.fundamental.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.computer_science.definitions.fundamental.storage import STORAGE
from definit_db.data.field.computer_science.definitions.fundamental.variable import VARIABLE
from definit_db.data.field.mathematics.definitions.fundamental.call import CALL
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.last_in_first_out import LAST_IN_FIRST_OUT
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER


class _StackMemory(Definition):
    plain_mentions = ("stack",)

    def _get_content(self) -> str:
        return f"""
A region of {COMPUTER_MEMORY.key.get_reference(phrase="computer memory")} used for static {MEMORY_ALLOCATION.key.get_reference(phrase="memory allocation")} during
{PROGRAM.key.get_reference()} execution. It {STORAGE.key.get_reference(phrase="stores")} {DATA.key.get_reference()} in a
{LAST_IN_FIRST_OUT.key.get_reference(phrase="last in first out")} {ORDER.key.get_reference(phrase="order")}, automatically {MEMORY_ALLOCATION.key.get_reference(phrase="allocating")} and
{DEALLOCATION.key.get_reference(phrase="deallocating")} memory as {FUNCTION.key.get_reference("functions")} are {CALL.key.get_reference(phrase="called")}
and return. The stack manages local {VARIABLE.key.get_reference("variables")} and
{FUNCTION.key.get_reference(phrase="function")} {CALL.key.get_reference(phrase="call")}
{DATA.key.get_reference(phrase="data")}.

---

For example, when a {FUNCTION.key.get_reference(phrase="function")} A {CALL.key.get_reference(phrase="calls")}
{FUNCTION.key.get_reference(phrase="function")} B, which in turn {CALL.key.get_reference(phrase="calls")}
{FUNCTION.key.get_reference(phrase="function")}
C, the stack grows as each {FUNCTION.key.get_reference(phrase="function")} is entered — C on top of B on top of A — and
shrinks in the reverse {ORDER.key.get_reference(phrase="order")} as each
{FUNCTION.key.get_reference(phrase="function")} returns: C first, then B, then A.
The local {DATA.key.get_reference(phrase="data")} of each {FUNCTION.key.get_reference(phrase="function")} is removed as
soon as that {FUNCTION.key.get_reference(phrase="function")} returns, which is what makes the
{ORDER.key.get_reference(phrase="ordering")}
{LAST_IN_FIRST_OUT.key.get_reference(phrase="last-in-first-out")}.
"""


STACK_MEMORY = _StackMemory(DefinitionKey(name="stack memory", field=FieldName.COMPUTER_SCIENCE))

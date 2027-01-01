from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.call_stack import CALL_STACK
from definit_db.data.field.computer_science.disk import DISK
from definit_db.data.field.computer_science.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.stack_memory import STACK_MEMORY
from definit_db.data.field.computer_science.variable import VARIABLE
from definit_db.data.field.mathematics.base_case import BASE_CASE
from definit_db.data.field.mathematics.call import CALL
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.recursion import RECURSION


class _StackOverflow(Definition):
    plain_mentions = ("stack",)

    def _get_content(self) -> str:
        return f"""
stack overflow occurs when a {PROGRAM.key.get_reference()} attempts to use more {STACK_MEMORY.key.get_reference(phrase="stack memory")} than
is available. This typically happens when the {CALL_STACK.key.get_reference(phrase="call stack")} grows too large, often due to excessive
{FUNCTION.key.get_reference()} {RECURSION.key.get_reference()} or {MEMORY_ALLOCATION.key.get_reference(phrase="allocating")} too many local
{VARIABLE.key.get_reference("variables")}. When stack overflow occurs, the {PROGRAM.key.get_reference(phrase="program")}
usually
terminates with an error.

---

For example, a {RECURSION.key.get_reference(phrase="recursive")} {FUNCTION.key.get_reference(phrase="function")} that
{CALL.key.get_reference(phrase="calls")} itself on every step without ever reaching a {BASE_CASE.key.get_reference(phrase="base case")}
keeps adding entries to the
{CALL_STACK.key.get_reference(phrase="call stack")}: one for the first {CALL.key.get_reference(phrase="call")},
another for the
{RECURSION.key.get_reference(phrase="recursive")} {CALL.key.get_reference(phrase="call")}, another for the next, and
so on. Because each entry consumes
{STACK_MEMORY.key.get_reference(phrase="stack memory")}, the stack eventually fills up and the next
{CALL.key.get_reference(phrase="call")} cannot be
placed, which is when the stack overflow occurs.

:::question
A {RECURSION.key.get_reference(phrase="recursive")} {FUNCTION.key.get_reference(phrase="function")} has no {BASE_CASE.key.get_reference(phrase="base case")} and keeps adding {CALL.key.get_reference(phrase="call")} entries. Which option predicts why the stack overflow happens?
- A) Too little {DISK.key.get_reference(phrase="disk")} capacity
- B) A slow network
- C) Too many open files
- D) The {CALL_STACK.key.get_reference(phrase="call stack")} growing too large, often due to excessive {FUNCTION.key.get_reference(phrase="function")} {RECURSION.key.get_reference(phrase="recursion")}
Correct: D
:::
"""


STACK_OVERFLOW = _StackOverflow(DefinitionKey(name="stack overflow", field=FieldName.COMPUTER_SCIENCE))

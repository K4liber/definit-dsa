from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.call_stack import CALL_STACK
from definit_db.data.field.computer_science.definitions.fundamental.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.computer_science.definitions.fundamental.stack_memory import STACK_MEMORY
from definit_db.data.field.computer_science.definitions.fundamental.variable import VARIABLE
from definit_db.data.field.mathematics.definitions.fundamental.call import CALL
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.problem.base_case import BASE_CASE
from definit_db.data.field.mathematics.definitions.problem.recursion import RECURSION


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
"""


STACK_OVERFLOW = _StackOverflow(DefinitionKey(name="stack overflow", field=FieldName.COMPUTER_SCIENCE))

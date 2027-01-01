from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.disk import DISK
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.stack_memory import STACK_MEMORY
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.variable import VARIABLE
from definit_db.data.field.mathematics.call import CALL
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.last_in_first_out import LAST_IN_FIRST_OUT
from definit_db.data.field.mathematics.order import ORDER


class _CallStack(Definition):
    plain_mentions = ("bottom-up",)

    def _get_content(self) -> str:
        return f"""
A region of {STACK_MEMORY.key.get_reference(phrase="stack memory")} that tracks active {FUNCTION.key.get_reference("function")}
{CALL.key.get_reference(phrase="calls")} during
{PROGRAM.key.get_reference()} execution. It {STORAGE.key.get_reference(phrase="stores")} {INFORMATION.key.get_reference()} about each
{FUNCTION.key.get_reference(phrase="function")} {CALL.key.get_reference(phrase="call")}, including where to return
after the
{FUNCTION.key.get_reference(phrase="function")} completes. When a {FUNCTION.key.get_reference(phrase="function")} is
{CALL.key.get_reference(phrase="called")}, its {INFORMATION.key.get_reference(phrase="information")} is added to the call stack, and when it returns, that
{INFORMATION.key.get_reference(phrase="information")} is removed in {LAST_IN_FIRST_OUT.key.get_reference(phrase="last in first out")}
{ORDER.key.get_reference(phrase="order")}.

---

For example, when `main` {CALL.key.get_reference(phrase="calls")} `compute`, which
{CALL.key.get_reference(phrase="calls")} `save`, the call stack grows bottom-up as `main`, then `compute`,
then `save`. When `save` returns, its entry is the first removed; `compute` then becomes the top again and resumes. The
most recently {CALL.key.get_reference(phrase="called")} {FUNCTION.key.get_reference(phrase="function")} is always the first to return, which is exactly the
{LAST_IN_FIRST_OUT.key.get_reference(phrase="last-in-first-out")} rule.

:::question
What does the call stack {STORAGE.key.get_reference(phrase="store")}?
- A) Only local {VARIABLE.key.get_reference(phrase="variables")}
- B) {INFORMATION.key.get_reference(phrase="Information")} about each active {CALL.key.get_reference(phrase="function call")}, including where to return after it completes
- C) The user's password
- D) Files on {DISK.key.get_reference(phrase="disk")}
Correct: B
:::
"""


CALL_STACK = _CallStack(
    DefinitionKey(name="call stack", field=FieldName.COMPUTER_SCIENCE),
    aliases=("execution stack", "runtime stack"),
)

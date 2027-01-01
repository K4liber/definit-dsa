from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.agent import AGENT
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.context_window import CONTEXT_WINDOW
from definit_db.data.field.computer_science.conversation_history import CONVERSATION_HISTORY
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.message import MESSAGE
from definit_db.data.field.computer_science.system_prompt import SYSTEM_PROMPT
from definit_db.data.field.computer_science.token import TOKEN


class _TokenBudget(Definition):
    plain_mentions = (
        "limit",
        "sets",
    )

    def _get_content(self) -> str:
        return f"""
A token budget is a limit on the number of
{TOKEN.key.get_reference(phrase="tokens")} that a request, a conversation, or an {AGENT.key.get_reference()} may use.
The budget is divided between the parts of the {CONTEXT.key.get_reference()}, for example a
number of {TOKEN.key.get_reference(phrase="tokens")} for the
{SYSTEM_PROMPT.key.get_reference(phrase="system prompt")}, for documents that were found for the request, for the
{CONVERSATION_HISTORY.key.get_reference(phrase="conversation history")}, and for the {COMPLETION.key.get_reference()}. A
token budget keeps the request inside the {CONTEXT_WINDOW.key.get_reference(phrase="context window")}, and it keeps the
cost of a request
predictable.

---

An {APPLICATION.key.get_reference(phrase="application")} uses a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} with a
{CONTEXT_WINDOW.key.get_reference(phrase="context window")} of 8,000
{TOKEN.key.get_reference(phrase="tokens")}. It sets the token budget for a request to: 500
{TOKEN.key.get_reference(phrase="tokens")} for the {SYSTEM_PROMPT.key.get_reference(phrase="system prompt")}, 2,000
{TOKEN.key.get_reference(phrase="tokens")} for found documents, 3,500 {TOKEN.key.get_reference(phrase="tokens")} for the
{CONVERSATION_HISTORY.key.get_reference(phrase="conversation history")}, and 2,000
{TOKEN.key.get_reference(phrase="tokens")} for the {COMPLETION.key.get_reference(phrase="completion")}. When the
{CONVERSATION_HISTORY.key.get_reference(phrase="conversation history")} grows longer than 3,500
{TOKEN.key.get_reference(phrase="tokens")}, the oldest {MESSAGE.key.get_reference(phrase="messages")} are left out.

:::question
A request has an 8,000 {TOKEN.key.get_reference(phrase="token")} budget: 500 for the {SYSTEM_PROMPT.key.get_reference(phrase="system prompt")}, 2,000 for documents, 3,500 for history, and 2,000 for {COMPLETION.key.get_reference(phrase="completion")}. If history grows to 4,000, what happens?
- A) The price increases
- B) Some old history must be left out
- C) The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} size becomes twice as large
- D) The time limit changes
Correct: B
:::
"""


TOKEN_BUDGET = _TokenBudget(
    key=DefinitionKey(
        name="token budget",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("context budget",),
)

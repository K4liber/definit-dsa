from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.agents.agent import AGENT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context_window import (
    CONTEXT_WINDOW,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.completion import COMPLETION
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.conversation_history import (
    CONVERSATION_HISTORY,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.message import MESSAGE
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.system_prompt import (
    SYSTEM_PROMPT,
)
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER


class _TokenBudget(Definition):
    plain_mentions = (
        "limit",
        "sets",
    )

    def _get_content(self) -> str:
        return f"""
A token budget is a limit on the {NUMBER.key.get_reference(phrase="number")} of
{TOKEN.key.get_reference(phrase="tokens")} that a request, a conversation, or an {AGENT.key.get_reference()} may use.
The budget is divided between the parts of the {CONTEXT.key.get_reference()}, for example a
{NUMBER.key.get_reference(phrase="number")} of {TOKEN.key.get_reference(phrase="tokens")} for the
{SYSTEM_PROMPT.key.get_reference(phrase="system prompt")}, for documents that were found for the request, for the
{CONVERSATION_HISTORY.key.get_reference(phrase="conversation history")}, and for the {COMPLETION.key.get_reference()}. A
token budget keeps the request inside the {CONTEXT_WINDOW.key.get_reference(phrase="context window")}, and it keeps the
cost of a request
predictable.

---

An application uses a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} with a
{CONTEXT_WINDOW.key.get_reference(phrase="context window")} of 8,000
{TOKEN.key.get_reference(phrase="tokens")}. It sets the token budget for a request to: 500
{TOKEN.key.get_reference(phrase="tokens")} for the {SYSTEM_PROMPT.key.get_reference(phrase="system prompt")}, 2,000
{TOKEN.key.get_reference(phrase="tokens")} for found documents, 3,500 {TOKEN.key.get_reference(phrase="tokens")} for the
{CONVERSATION_HISTORY.key.get_reference(phrase="conversation history")}, and 2,000
{TOKEN.key.get_reference(phrase="tokens")} for the {COMPLETION.key.get_reference(phrase="completion")}. When the
{CONVERSATION_HISTORY.key.get_reference(phrase="conversation history")} grows longer than 3,500
{TOKEN.key.get_reference(phrase="tokens")}, the oldest {MESSAGE.key.get_reference(phrase="messages")} are left out.
"""


TOKEN_BUDGET = _TokenBudget(
    key=DefinitionKey(
        name="token budget",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("context budget",),
)

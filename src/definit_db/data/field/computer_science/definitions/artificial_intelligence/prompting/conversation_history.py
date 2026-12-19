from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context_window import (
    CONTEXT_WINDOW,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.message import MESSAGE
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _ConversationHistory(Definition):
    def _get_content(self) -> str:
        return f"""
The conversation history is the {SEQUENCE.key.get_reference()} of all {MESSAGE.key.get_reference(phrase="messages")}
exchanged so far in a conversation with a language model. A language model keeps no state between requests, so the
history has to be sent together with every new {MESSAGE.key.get_reference(phrase="message")}; it is only through the
history that the model knows what was said before. The history occupies {TOKEN.key.get_reference(phrase="tokens")} in
the {CONTEXT.key.get_reference()}, so a long conversation eventually no longer fits in the
{CONTEXT_WINDOW.key.get_reference(phrase="context window")}.

---

A user asks `Who wrote Hamlet?` and the model answers `William Shakespeare`. When the user then
asks `When was he born?`, the application sends the two earlier {MESSAGE.key.get_reference(phrase="messages")} together
with the new question. From the history, the model knows that `he` refers to William Shakespeare, and it
answers `In 1564`. If only the last question were sent, the model would not know who `he` is.
"""


CONVERSATION_HISTORY = _ConversationHistory(
    key=DefinitionKey(
        name="conversation history",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("chat history", "message history"),
)

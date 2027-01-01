from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.computational_state import COMPUTATIONAL_STATE
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.context_window import CONTEXT_WINDOW
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.message import MESSAGE
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _ConversationHistory(Definition):
    plain_mentions = ("refers",)

    def _get_content(self) -> str:
        return f"""
The conversation history is the {SEQUENCE.key.get_reference()} of all {MESSAGE.key.get_reference(phrase="messages")}
exchanged so far in a conversation with a {LANGUAGE_MODEL.key.get_reference(phrase="language model")}. A
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} keeps no
{COMPUTATIONAL_STATE.key.get_reference(phrase="state")} between requests, so the
history has to be sent together with every new {MESSAGE.key.get_reference(phrase="message")}; it is only through the
history that the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} knows what was said before. The history
occupies {TOKEN.key.get_reference(phrase="tokens")} in
the {CONTEXT.key.get_reference()}, so a long conversation eventually no longer fits in the
{CONTEXT_WINDOW.key.get_reference(phrase="context window")}.

---

A user asks `Who wrote Hamlet?` and the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} answers
`William Shakespeare`. When the user then
asks `When was he born?`, the {APPLICATION.key.get_reference(phrase="application")} sends the two earlier
{MESSAGE.key.get_reference(phrase="messages")} together
with the new question. From the history, the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} knows that
`he` refers to William Shakespeare, and it
answers `In 1564`. If only the last question were sent, the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} would not know who `he` is.

:::question
A user first asks `Who wrote Hamlet?` and then `When was he born?`, but only the second {MESSAGE.key.get_reference(phrase="message")} is sent. Why is the earlier {MESSAGE.key.get_reference(phrase="message")} needed to understand `he`?
- A) To make {MESSAGE.key.get_reference(phrase="messages")} shorter
- B) To increase the {CONTEXT_WINDOW.key.get_reference(phrase="context window")}
- C) Because the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} keeps no {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} between requests; only through the history does it know what was said before
- D) Because {MESSAGE.key.get_reference(phrase="messages")} are never deleted
Correct: C
:::
"""


CONVERSATION_HISTORY = _ConversationHistory(
    key=DefinitionKey(
        name="conversation history",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("chat history", "message history"),
)

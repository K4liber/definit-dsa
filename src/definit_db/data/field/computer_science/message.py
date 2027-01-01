from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.role import ROLE
from definit_db.data.field.computer_science.string import STRING
from definit_db.data.field.computer_science.token import TOKEN


class _Message(Definition):
    forms = ("messages",)

    plain_mentions = ("states", "unit")

    def _get_content(self) -> str:
        return f"""
A message is a single unit of a conversation with a {LANGUAGE_MODEL.key.get_reference(phrase="language model")}: a
piece of content, usually a
{STRING.key.get_reference()} of text, together with the {ROLE.key.get_reference(phrase="role")} of its author. The
{ROLE.key.get_reference(phrase="role")} states who the message
comes from, for example the user who writes a request, or the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that answers it. The messages exchanged
so far form the {PROMPT.key.get_reference()} that the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
receives; the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} has no memory of anything
that is not in the messages.

---

A chat starts with the message `Name a color.` from the user, and the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} answers with `Blue`. When the
user then sends `Another one.`, the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} receives all three
messages, so it knows that it should name a
different color.

:::question
A chat entry contains the text `Blue` and the author {ROLE.key.get_reference(phrase="role")} `assistant`. Which option best classifies this entry?
- A) A piece of content together with the {ROLE.key.get_reference(phrase="role")} of its author
- B) Only text
- C) Only a {ROLE.key.get_reference(phrase="role")}
- D) A {TOKEN.key.get_reference(phrase="token")} id
Correct: A
:::
"""


MESSAGE = _Message(
    key=DefinitionKey(
        name="message",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("chat message",),
)

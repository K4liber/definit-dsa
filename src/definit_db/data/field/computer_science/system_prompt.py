from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.message import MESSAGE
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.role import ROLE
from definit_db.data.field.mathematics.instruction import INSTRUCTION


class _SystemPrompt(Definition):
    plain_mentions = (
        "meant",
        "translation",
    )

    def _get_content(self) -> str:
        return f"""
A system prompt is a {MESSAGE.key.get_reference()} that gives a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} the
{INSTRUCTION.key.get_reference(phrase="instructions")} for a whole conversation, such as its
{ROLE.key.get_reference(phrase="role")}, the format of its
answers, or what it should refuse to do. It is placed before the {MESSAGE.key.get_reference(phrase="messages")} of the
user, it stays the same while the conversation continues, and it is meant to take precedence over them. In this way, one
{PROMPT.key.get_reference()} guides every {COMPLETION.key.get_reference(phrase="completion")} of the conversation.

---

A translation {APPLICATION.key.get_reference(phrase="application")} starts every conversation with the system
prompt `Translate every user message into German. Reply with the translation only.` The user then sends plain English
sentences, and the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} answers each of them with its German
translation. Without the system prompt, the same
{MESSAGE.key.get_reference(phrase="messages")} would be treated as ordinary requests and answered in English.

:::question
What is a system prompt?
- A) A {MESSAGE.key.get_reference(phrase="message")} from the user
- B) The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}'s answer
- C) A final value
- D) A {MESSAGE.key.get_reference(phrase="message")} that gives the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} {INSTRUCTION.key.get_reference(phrase="instructions")} for a whole conversation, placed before the user's {MESSAGE.key.get_reference(phrase="message")}s and meant to take precedence over them
Correct: D
:::
"""


SYSTEM_PROMPT = _SystemPrompt(
    key=DefinitionKey(
        name="system prompt",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("system message", "system instruction"),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.message import MESSAGE
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.mathematics.definitions.fundamental.instruction import INSTRUCTION


class _SystemPrompt(Definition):
    def _get_content(self) -> str:
        return f"""
A system prompt is a {MESSAGE.key.get_reference()} that gives a language model the
{INSTRUCTION.key.get_reference(phrase="instructions")} for a whole conversation, such as its role, the format of its
answers, or what it should refuse to do. It is placed before the {MESSAGE.key.get_reference(phrase="messages")} of the
user, it stays the same while the conversation continues, and it is meant to take precedence over them. In this way, one
{PROMPT.key.get_reference()} guides every completion of the conversation.

---

A translation application starts every conversation with the system
prompt `Translate every user message into German. Reply with the translation only.` The user then sends plain English
sentences, and the model answers each of them with its German translation. Without the system prompt, the same
{MESSAGE.key.get_reference(phrase="messages")} would be treated as ordinary requests and answered in English.
"""


SYSTEM_PROMPT = _SystemPrompt(
    key=DefinitionKey(
        name="system prompt",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("system message", "system instruction"),
)

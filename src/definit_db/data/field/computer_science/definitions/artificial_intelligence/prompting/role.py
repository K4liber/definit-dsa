from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.message import MESSAGE
from definit_db.data.field.mathematics.definitions.fundamental.instruction import INSTRUCTION
from definit_db.data.field.mathematics.definitions.notations.label import LABEL


class _Role(Definition):
    def _get_content(self) -> str:
        return f"""
A role is the {LABEL.key.get_reference()} that says who is the author of a {MESSAGE.key.get_reference()} in
a conversation with a {LANGUAGE_MODEL.key.get_reference(phrase="language model")}. Common roles are `system` for
{INSTRUCTION.key.get_reference(phrase="instructions")} that define how the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} should behave, `user` for
requests written by the user, and `assistant` for the answers of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} uses the roles to tell
{INSTRUCTION.key.get_reference(phrase="instructions")} and questions from its own earlier answers.

---

In a conversation, the {MESSAGE.key.get_reference(phrase="message")} `You are a concise assistant.` has the
role `system`, the {MESSAGE.key.get_reference(phrase="message")} `What is the capital of France?` has the role `user`,
and the {MESSAGE.key.get_reference(phrase="message")} `Paris.` has the role `assistant`. The same text would be treated
differently with another role: as a user {MESSAGE.key.get_reference(phrase="message")}, `What is the capital of France?`
is a request to answer, not something the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} wrote.
"""


ROLE = _Role(
    key=DefinitionKey(
        name="role",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("message role",),
)

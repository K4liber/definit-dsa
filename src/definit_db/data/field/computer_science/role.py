from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.label import LABEL


class _Role(Definition):
    forms = ("roles",)

    def _get_content(self) -> str:
        return f"""
A role is the {LABEL.key.get_reference()} that says who is the author of a piece of text in
a conversation with a {LANGUAGE_MODEL.key.get_reference(phrase="language model")}. Common roles are `system` for
{INSTRUCTION.key.get_reference(phrase="instructions")} that define how the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} should behave, `user` for
requests written by the user, and `assistant` for the answers of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} uses the roles to tell
{INSTRUCTION.key.get_reference(phrase="instructions")} and questions from its own earlier answers.

---

In a conversation, the text `You are a concise assistant.` has the
role `system`, `What is the capital of France?` has the role `user`,
and `Paris.` has the role `assistant`. The same text would be treated
differently with another role: with the role `user`, `What is the capital of France?`
is a request to answer, not something the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} wrote.

:::question
The text `You are concise` is {LABEL.key.get_reference(phrase="labeled")} system rather than user. Which option describes what this role specifies?
- A) The user's requests
- B) The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}'s answers
- C) {INSTRUCTION.key.get_reference(phrase="Instructions")} that define how the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} should behave
- D) A final value
Correct: C
:::
"""


ROLE = _Role(
    key=DefinitionKey(
        name="role",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("message role",),
)

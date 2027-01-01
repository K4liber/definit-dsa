from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.context_window import CONTEXT_WINDOW
from definit_db.data.field.computer_science.conversation_history import CONVERSATION_HISTORY
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.message import MESSAGE
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.prompt_engineering import PROMPT_ENGINEERING
from definit_db.data.field.computer_science.system_prompt import SYSTEM_PROMPT
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.computer_science.tool import TOOL
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.order import ORDER


class _ContextEngineering(Definition):
    plain_mentions = (
        "limited",
        "product",
    )

    def _get_content(self) -> str:
        return f"""
Context engineering is the practice of deciding what goes into the {CONTEXT.key.get_reference()} of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} for each request, and in which
{ORDER.key.get_reference(phrase="order")}: the
{INSTRUCTION.key.get_reference(phrase="instructions")}, the
{CONVERSATION_HISTORY.key.get_reference(phrase="conversation history")}, the relevant documents, and the
available {TOOL.key.get_reference(phrase="tools")}. The
{CONTEXT_WINDOW.key.get_reference(phrase="context window")} is limited, so the content has to be selected,
shortened, and organized, so that the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} gets exactly the
{INFORMATION.key.get_reference()} that it needs
and nothing more.
{PROMPT_ENGINEERING.key.get_reference(phrase="Prompt engineering")} covers the wording of one
{PROMPT.key.get_reference()}. Context engineering covers everything that the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} sees.

---

A support {APPLICATION.key.get_reference(phrase="application")} that answers questions about a product puts into
each request: the
{SYSTEM_PROMPT.key.get_reference(phrase="system prompt")} with the rules of the assistant, the last few
{MESSAGE.key.get_reference(phrase="messages")} of the
conversation, and the three help articles that are most relevant to the question. Older
{MESSAGE.key.get_reference(phrase="messages")} and all other articles
are left out, so that everything fits in the {CONTEXT_WINDOW.key.get_reference(phrase="context window")}.

:::question
A request has no room left, so older {MESSAGE.key.get_reference(phrase="messages")} and other articles are removed. Which option explains why?
- A) Because the {CONTEXT_WINDOW.key.get_reference(phrase="context window")} is limited, so the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} should get exactly the {INFORMATION.key.get_reference(phrase="information")} it needs and nothing more
- B) Because {TOKEN.key.get_reference(phrase="tokens")} cost nothing
- C) Because {MACHINE_LEARNING_MODEL.key.get_reference(phrase="models")} dislike text
- D) Because {PROMPT.key.get_reference(phrase="prompts")} are always short
Correct: A
:::
"""


CONTEXT_ENGINEERING = _ContextEngineering(
    key=DefinitionKey(
        name="context engineering",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

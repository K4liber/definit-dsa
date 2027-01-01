from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.agent import AGENT
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.computational_state import COMPUTATIONAL_STATE
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.context_window import CONTEXT_WINDOW
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.information import INFORMATION


class _AgentMemory(Definition):
    plain_mentions = (
        "limited",
        "term",
    )

    def _get_content(self) -> str:
        return f"""
Agent memory is the {INFORMATION.key.get_reference()} that an {AGENT.key.get_reference()} keeps between the
steps of a task and between separate tasks, so that it can use it later. The
{CONTEXT_WINDOW.key.get_reference(phrase="context window")} of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is limited, and the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} keeps no
{COMPUTATIONAL_STATE.key.get_reference(phrase="state")} between requests. Therefore, the memory is kept outside the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}, in a file or in a database, which is
its {STORAGE.key.get_reference()}, and the relevant parts of it are put into the {CONTEXT.key.get_reference()}
when they are needed. Short-term memory holds the current conversation. Long-term memory holds facts and
earlier experiences that may be useful again.

---

A user tells a personal assistant {AGENT.key.get_reference(phrase="agent")} `I am vegetarian`. The
{AGENT.key.get_reference(phrase="agent")} {STORAGE.key.get_reference(phrase="stores")} this fact in its long-term memory. A week later, the user
asks `Suggest a restaurant`. The {APPLICATION.key.get_reference(phrase="application")} puts the
{STORAGE.key.get_reference(phrase="stored")} fact into the {CONTEXT.key.get_reference(phrase="context")}
before the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} answers, so the
{AGENT.key.get_reference(phrase="agent")} suggests only vegetarian restaurants. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} itself does not remember anything. The
{APPLICATION.key.get_reference(phrase="application")} does.

:::question
Why is agent memory kept outside the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}, in a file or database?
- A) Because the {CONTEXT_WINDOW.key.get_reference(phrase="context window")} is limited and the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} keeps no {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} between requests
- B) Because files are faster
- C) Because {MACHINE_LEARNING_MODEL.key.get_reference(phrase="models")} cannot read
- D) Because databases are cheaper
Correct: A
:::
"""


AGENT_MEMORY = _AgentMemory(
    key=DefinitionKey(
        name="agent memory",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("LLM agent memory",),
)

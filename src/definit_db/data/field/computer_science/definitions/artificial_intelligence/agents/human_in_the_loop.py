from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.agents.agent import AGENT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.agents.planning import PLANNING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.agents.tool import TOOL
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.fundamental.software_system import SOFTWARE_SYSTEM


class _HumanInTheLoop(Definition):
    plain_mentions = (
        "calls",
        "process",
    )

    def _get_content(self) -> str:
        return f"""
Human-in-the-loop is a design in which a person has to approve or carry out one or more steps of a process before the
process continues. In a {SOFTWARE_SYSTEM.key.get_reference(phrase="software system")} with an
{AGENT.key.get_reference()}, the {AGENT.key.get_reference(phrase="agent")} stops before an action that is risky or hard
to undo, such as a payment or sending an email. It shows the {PLANNING.key.get_reference(phrase="planned")} action to the person and continues only when the
person approves. Human-in-the-loop catches the mistakes of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} before they have real
consequences.

---

An {AGENT.key.get_reference(phrase="agent")} that manages emails writes a draft answer to an important customer. Before
the email is sent, the {AGENT.key.get_reference(phrase="agent")} shows the draft to the user and waits. The user
corrects two sentences and approves. Only then the {AGENT.key.get_reference(phrase="agent")} calls the
{TOOL.key.get_reference(phrase="tool")} that sends the email. Emails that the {AGENT.key.get_reference(phrase="agent")}
marks as unimportant are sent without approval.
"""


HUMAN_IN_THE_LOOP = _HumanInTheLoop(
    key=DefinitionKey(
        name="human-in-the-loop",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("human in the loop", "HITL"),
)

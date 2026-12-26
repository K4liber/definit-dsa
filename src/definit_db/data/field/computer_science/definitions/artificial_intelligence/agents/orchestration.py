from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.agents.agent import AGENT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.agents.multi_agent_system import (
    MULTI_AGENT_SYSTEM,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.agents.tool import TOOL
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.message import MESSAGE
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.mathematics.definitions.fundamental.call import CALL
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _Orchestration(Definition):
    plain_mentions = ("problems",)

    def _get_content(self) -> str:
        return f"""
Orchestration is the coordination of the {AGENT.key.get_reference(phrase="agents")},
{TOOL.key.get_reference(phrase="tools")}, and {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
{CALL.key.get_reference(phrase="calls")} in a system. The orchestration decides which
{AGENT.key.get_reference(phrase="agent")} or {TOOL.key.get_reference(phrase="tool")} is {CALL.key.get_reference(phrase="called")}, with which
{INPUT_DATA.key.get_reference(phrase="input")}, in which {ORDER.key.get_reference(phrase="order")}, and what happens
with the {RESULT.key.get_reference(phrase="result")}. The orchestration can
be a fixed {SEQUENCE.key.get_reference()} of steps that the programmer writes as a {PROGRAM.key.get_reference()}. It can
also be done by an {AGENT.key.get_reference(phrase="agent")}, the orchestrator, which gives tasks to the other
{AGENT.key.get_reference(phrase="agents")} of a {MULTI_AGENT_SYSTEM.key.get_reference(phrase="multi-agent system")}.

---

A customer support system routes every incoming {MESSAGE.key.get_reference(phrase="message")}.
{MESSAGE.key.get_reference(phrase="Messages")} about invoices go to an
{AGENT.key.get_reference(phrase="agent")} with access to the billing {TOOL.key.get_reference(phrase="tools")}.
{MESSAGE.key.get_reference(phrase="Messages")}
about technical problems go to an {AGENT.key.get_reference(phrase="agent")} with access to the manuals. All other
{MESSAGE.key.get_reference(phrase="messages")} are answered by a single {CALL.key.get_reference(phrase="call")} to
a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}. The orchestration decides which way each
{MESSAGE.key.get_reference(phrase="message")} goes before any
{AGENT.key.get_reference(phrase="agent")} is {CALL.key.get_reference(phrase="called")}.
"""


ORCHESTRATION = _Orchestration(
    key=DefinitionKey(
        name="orchestration",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("agent orchestration",),
)

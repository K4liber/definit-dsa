from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.agent import AGENT
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.context_window import CONTEXT_WINDOW
from definit_db.data.field.computer_science.knowledge import KNOWLEDGE
from definit_db.data.field.computer_science.role import ROLE
from definit_db.data.field.computer_science.software_system import SOFTWARE_SYSTEM
from definit_db.data.field.computer_science.tool import TOOL
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.result import RESULT


class _MultiAgentSystem(Definition):
    plain_mentions = ("lists",)

    def _get_content(self) -> str:
        return f"""
A multi-agent system is a {SOFTWARE_SYSTEM.key.get_reference(phrase="software system")} in which several
{AGENT.key.get_reference(phrase="agents")} work together on a task, each with its own {ROLE.key.get_reference()}, its
own {TOOL.key.get_reference(phrase="tools")}, and its own {CONTEXT.key.get_reference()}. The
{AGENT.key.get_reference(phrase="agents")} split the task between them, for example into writing and reviewing, or into
different areas of {KNOWLEDGE.key.get_reference()}, and they exchange the {RESULT.key.get_reference(phrase="results")} of their work.
Splitting a task between several
{AGENT.key.get_reference(phrase="agents")} keeps the {CONTEXT_WINDOW.key.get_reference(phrase="context window")} of each
{AGENT.key.get_reference(phrase="agent")} small, and the separation of the {ROLE.key.get_reference(phrase="roles")}
often gives better {RESULT.key.get_reference(phrase="results")} than one {AGENT.key.get_reference(phrase="agent")}
that does everything.

---

To write a technical article, one {AGENT.key.get_reference(phrase="agent")} collects
{INFORMATION.key.get_reference(phrase="information")} with a search
{TOOL.key.get_reference(phrase="tool")}. A second {AGENT.key.get_reference(phrase="agent")} writes the article from the
collected {INFORMATION.key.get_reference(phrase="information")}. A third {AGENT.key.get_reference(phrase="agent")}
reviews the article and lists its mistakes. The
writer corrects the article, and the reviewer checks it again, until no mistakes are found.

:::question
One {AGENT.key.get_reference(phrase="agent")} searches, another writes, and a third reviews. Which option identifies a benefit of this split?
- A) It uses more memory
- B) It removes the need for {TOOL.key.get_reference(phrase="tools")}
- C) It avoids {RESULT.key.get_reference(phrase="results")}
- D) It keeps the {CONTEXT_WINDOW.key.get_reference(phrase="context window")} of each {AGENT.key.get_reference(phrase="agent")} small and separates responsibilities
Correct: D
:::
"""


MULTI_AGENT_SYSTEM = _MultiAgentSystem(
    key=DefinitionKey(
        name="multi-agent system",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("multi-agent systems",),
)

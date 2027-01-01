from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.tool import TOOL


class _ModelContextProtocol(Definition):
    plain_mentions = ("coding",)

    def _get_content(self) -> str:
        return f"""
Model Context Protocol is an open standard that describes how an
{APPLICATION.key.get_reference(phrase="application")} connects a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} to external {TOOL.key.get_reference(phrase="tools")} and
sources of {DATA.key.get_reference()}. An {APPLICATION.key.get_reference(phrase="application")} that supports
MCP is the client. A service that implements MCP is
the server. It provides {TOOL.key.get_reference(phrase="tools")}, {DATA.key.get_reference(phrase="data")}, and
{PROMPT.key.get_reference(phrase="prompts")} in a standard format. Because the format is the same for all services, a
{PROGRAM.key.get_reference()} that provides a {TOOL.key.get_reference(phrase="tool")} has to be written only once. Every
{APPLICATION.key.get_reference(phrase="application")} that supports the standard can use it.

---

A company writes an MCP server for its internal calendar. From then on, every
{APPLICATION.key.get_reference(phrase="application")} that supports
MCP can use the calendar: a coding assistant in an editor as well as a chat
{APPLICATION.key.get_reference(phrase="application")}. The company does
not have to adapt the calendar to each {APPLICATION.key.get_reference(phrase="application")}, because the
calendar is described once, in the format
of the protocol.

:::question
A calendar {TOOL.key.get_reference(phrase="tool")} is described once and used by two MCP-supporting {APPLICATION.key.get_reference(phrase="applications")}. Which option identifies the benefit?
- A) It makes {MACHINE_LEARNING_MODEL.key.get_reference(phrase="models")} smaller
- B) It removes all costs
- C) A {PROGRAM.key.get_reference(phrase="program")} that provides a {TOOL.key.get_reference(phrase="tool")} has to be written only once, and every {APPLICATION.key.get_reference(phrase="application")} supporting MCP can use it
- D) It deletes {MACHINE_LEARNING_MODEL.key.get_reference(phrase="models")}
Correct: C
:::
"""


MODEL_CONTEXT_PROTOCOL = _ModelContextProtocol(
    key=DefinitionKey(
        name="Model Context Protocol",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("MCP",),
)

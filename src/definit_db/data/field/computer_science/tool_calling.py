from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.structured_output import STRUCTURED_OUTPUT
from definit_db.data.field.computer_science.tool import TOOL
from definit_db.data.field.mathematics.result import RESULT


class _ToolCalling(Definition):
    plain_mentions = (
        "degrees",
        "based",
        "process",
    )

    def _get_content(self) -> str:
        return f"""
Tool calling is the process in which a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} asks for a {TOOL.key.get_reference()} to be used. In its
{COMPLETION.key.get_reference()}, the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} names the
{TOOL.key.get_reference(phrase="tool")} and gives the values for
it in a {STRUCTURED_OUTPUT.key.get_reference(phrase="structured output")}. The {PROGRAM.key.get_reference()} that runs
the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} executes the {TOOL.key.get_reference(phrase="tool")}
and returns the {RESULT.key.get_reference(phrase="result")} to the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}, which then continues
with the {RESULT.key.get_reference(phrase="result")}. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
decides which
{TOOL.key.get_reference(phrase="tool")} to use based on the descriptions of the
{TOOL.key.get_reference(phrase="tools")} and on the {CONTEXT.key.get_reference()}. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} itself does not execute
anything.

---

A user writes `What is the weather in Berlin?`. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
returns a request with the
{TOOL.key.get_reference(phrase="tool")} name `get_weather` and the value `Berlin`. The
{APPLICATION.key.get_reference(phrase="application")} runs the weather
service, which returns `12 degrees, rain`, and gives this {RESULT.key.get_reference(phrase="result")} back to the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} then answers `It is 12
degrees and
raining in Berlin.`

:::question
In this example, what does the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} do after the {TOOL.key.get_reference(phrase="tool")} {RESULT.key.get_reference(phrase="result")} is returned?
- A) It stops forever
- B) It deletes the {CONTEXT.key.get_reference(phrase="context")}
- C) It changes the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}'s size
- D) It continues with the {RESULT.key.get_reference(phrase="result")}
Correct: D
:::
"""


TOOL_CALLING = _ToolCalling(
    key=DefinitionKey(
        name="tool calling",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("function calling", "tool call", "tool use"),
)

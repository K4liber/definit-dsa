from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.result import RESULT


class _Tool(Definition):
    forms = ("tools",)

    plain_mentions = ("set",)

    def _get_content(self) -> str:
        return f"""
A tool is a {PROGRAM.key.get_reference()} or a service that a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} can ask to be used, for example a web search, a calculator,
or a query to a database. A tool is described with a name, a description of what it does, and a description of the
values that it needs as {INPUT_DATA.key.get_reference(phrase="input")}. The
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} does not run the tool itself. It only decides that the tool
should be used and with which values.

---

A weather tool is described with the name `get_weather`, the description `Returns the current weather for a city`, and
one required value, `city`. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} cannot know the weather,
but it can ask for this tool with `city` set to `Berlin`.
The {PROGRAM.key.get_reference(phrase="program")} that runs the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} executes the tool and gives the
{RESULT.key.get_reference(phrase="result")} back
to the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}.

:::question
A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} requests a weather tool with the city set to Berlin. Which component executes the request?
- A) The {PROGRAM.key.get_reference(phrase="program")} that runs the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}; the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} only decides that the tool should be used and with which values
- B) The {LANGUAGE_MODEL.key.get_reference(phrase="language model")} itself
- C) The user manually
- D) No one
Correct: A
:::
"""


TOOL = _Tool(
    key=DefinitionKey(
        name="tool",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("external tool",),
)

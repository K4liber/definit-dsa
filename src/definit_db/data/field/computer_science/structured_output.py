from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.data_schema import DATA_SCHEMA
from definit_db.data.field.computer_science.json import JSON
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.parsing import PARSING
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.table import TABLE


class _StructuredOutput(Definition):
    plain_mentions = ("processed",)

    def _get_content(self) -> str:
        return f"""
Structured output is a {COMPLETION.key.get_reference()} of a {LANGUAGE_MODEL.key.get_reference(phrase="language model")}
that follows a fixed format which a {PROGRAM.key.get_reference()} can read directly, such as
{JSON.key.get_reference(phrase="JSON")} or a
{TABLE.key.get_reference()} with fixed columns. The format is described in the {PROMPT.key.get_reference()}, with a
{DATA_SCHEMA.key.get_reference(phrase="schema")} or with an example, and the
{PROGRAM.key.get_reference(phrase="program")} {PARSING.key.get_reference(phrase="parses")} the
{COMPLETION.key.get_reference(phrase="completion")} to get the {DATA.key.get_reference()} out of it. Structured output
is needed when the {COMPLETION.key.get_reference(phrase="completion")} is processed by another
{PROGRAM.key.get_reference(phrase="program")} instead of being read by a person.

---

The {PROMPT.key.get_reference(phrase="prompt")}
`Extract the name and the age from the text below. Reply in {JSON.key.get_reference(phrase="JSON")} with the keys "name" and "age". Text: Anna is 30 years old.`
makes the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} answer `{{"name": "Anna", "age": 30}}`. A
{PROGRAM.key.get_reference(phrase="program")} reads this
answer directly and uses the two values, without having to understand a sentence written in natural
language.

:::question
A {PROGRAM.key.get_reference(phrase="program")} needs a name and an age as {JSON.key.get_reference(phrase="JSON")} fields rather than a sentence. Which option explains why structured output is used?
- A) To make text prettier
- B) To shorten the {PROMPT.key.get_reference(phrase="prompt")}
- C) To avoid {TOKEN.key.get_reference(phrase="tokens")}
- D) So a {PROGRAM.key.get_reference(phrase="program")} can read the {COMPLETION.key.get_reference(phrase="completion")} directly, for example {JSON.key.get_reference(phrase="JSON")} or a {TABLE.key.get_reference(phrase="table")} with fixed columns, and {PARSING.key.get_reference(phrase="parse")} the {DATA.key.get_reference(phrase="data")} out of it
Correct: D
:::
"""


STRUCTURED_OUTPUT = _StructuredOutput(
    key=DefinitionKey(
        name="structured output",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("structured outputs",),
)

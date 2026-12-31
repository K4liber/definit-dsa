from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.completion import COMPLETION
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.computer_science.definitions.fundamental.data_schema import DATA_SCHEMA
from definit_db.data.field.computer_science.definitions.fundamental.json import JSON
from definit_db.data.field.computer_science.definitions.fundamental.parsing import PARSING
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.mathematics.definitions.fundamental.table import TABLE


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
"""


STRUCTURED_OUTPUT = _StructuredOutput(
    key=DefinitionKey(
        name="structured output",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("structured outputs",),
)

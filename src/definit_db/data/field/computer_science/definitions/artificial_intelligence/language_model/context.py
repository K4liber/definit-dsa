from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _Context(Definition):
    plain_mentions = ("based",)

    def _get_content(self) -> str:
        return f"""
The context is the {SEQUENCE.key.get_reference()} of {TOKEN.key.get_reference(phrase="tokens")} that a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}
takes into account when it produces its {OUTPUT.key.get_reference(phrase="output")}. It is the entire view that the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} has of a conversation: every
{TOKEN.key.get_reference(phrase="token")} in the context can influence the
{OUTPUT.key.get_reference(phrase="output")}, and nothing outside the context can.
The context starts with the {PROMPT.key.get_reference(phrase="prompt")} and grows with every
{TOKEN.key.get_reference(phrase="token")} the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} generates.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is given the {PROMPT.key.get_reference(phrase="prompt")}
`Translate to French: hello`, and
the {TOKEN.key.get_reference(phrase="tokens")} of this
{PROMPT.key.get_reference(phrase="prompt")} form the context. After the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} generates `Bonjour`,
the context consists of the {PROMPT.key.get_reference(phrase="prompt")} followed by `Bonjour`,
and the next {TOKEN.key.get_reference(phrase="token")} is
chosen based on this longer context.
"""


CONTEXT = _Context(
    key=DefinitionKey(
        name="context",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("model context",),
)

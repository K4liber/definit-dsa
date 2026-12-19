from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _Context(Definition):
    def _get_content(self) -> str:
        return f"""
The context is the {SEQUENCE.key.get_reference()} of {TOKEN.key.get_reference(phrase="tokens")} that a language model
takes into account when it produces its output. It is the entire view that the model has of a conversation: every
{TOKEN.key.get_reference(phrase="token")} in the context can influence the output, and nothing outside the context can.
The context starts with the prompt and grows with every {TOKEN.key.get_reference(phrase="token")} the
model generates.

---

A model is given the prompt `Translate to French: hello`, and the {TOKEN.key.get_reference(phrase="tokens")} of this
prompt form the context. After the model generates `Bonjour`, the context consists of the prompt followed by `Bonjour`,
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

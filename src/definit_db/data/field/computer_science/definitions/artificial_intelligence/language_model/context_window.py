from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER


class _ContextWindow(Definition):
    def _get_content(self) -> str:
        return f"""
The context window is the maximum {NUMBER.key.get_reference(phrase="number")} of
{TOKEN.key.get_reference(phrase="tokens")} that fit in the {CONTEXT.key.get_reference()} of a language model.
The {INPUT_DATA.key.get_reference(phrase="input")} and the generated output share this limit: a longer prompt
leaves less room for the output. Content that does not fit in the context window is not seen by the model at
all. The size of the context window is a fixed property of the model.

---

A model with a context window of 8,000 {TOKEN.key.get_reference(phrase="tokens")} that receives a prompt of 6,000
{TOKEN.key.get_reference(phrase="tokens")} can generate at most about 2,000 {TOKEN.key.get_reference(phrase="tokens")}
before the {CONTEXT.key.get_reference(phrase="context")} is full. To process a book of 100,000
{TOKEN.key.get_reference(phrase="tokens")} with such a model, the book has to be split into parts that each fit in the
context window.
"""


CONTEXT_WINDOW = _ContextWindow(
    key=DefinitionKey(
        name="context window",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("context length", "context size"),
)

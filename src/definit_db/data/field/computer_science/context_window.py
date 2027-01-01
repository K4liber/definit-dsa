from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT


class _ContextWindow(Definition):
    plain_mentions = (
        "leaves",
        "limit",
        "process",
    )

    def _get_content(self) -> str:
        return f"""
The context window is the maximum number of
{TOKEN.key.get_reference(phrase="tokens")} that fit in the {CONTEXT.key.get_reference()} of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}.
The {INPUT_DATA.key.get_reference(phrase="input")} and the generated {OUTPUT.key.get_reference(phrase="output")}
share this limit: a longer {PROMPT.key.get_reference(phrase="prompt")}
leaves less room for the {OUTPUT.key.get_reference(phrase="output")}. Content that does not fit in the context
window is not seen by the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} at
all. The size of the context window is a fixed property of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} with a context window of 8,000
{TOKEN.key.get_reference(phrase="tokens")} that receives a {PROMPT.key.get_reference(phrase="prompt")} of 6,000
{TOKEN.key.get_reference(phrase="tokens")} can generate at most about 2,000 {TOKEN.key.get_reference(phrase="tokens")}
before the {CONTEXT.key.get_reference(phrase="context")} is full. To process a book of 100,000
{TOKEN.key.get_reference(phrase="tokens")} with such a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")},
the book has to be split into parts that each fit in the
context window.

:::question
The context window holds 8,000 {TOKEN.key.get_reference(phrase="tokens")}, and the {INPUT_DATA.key.get_reference(phrase="input")} already contains 5,000 {TOKEN.key.get_reference(phrase="tokens")}. About how many {TOKEN.key.get_reference(phrase="tokens")} can still be generated?
- A) 2,000 {TOKEN.key.get_reference(phrase="tokens")}
- B) 3,000 {TOKEN.key.get_reference(phrase="tokens")}
- C) 5,000 {TOKEN.key.get_reference(phrase="tokens")}
- D) 8,000 {TOKEN.key.get_reference(phrase="tokens")}
Correct: B
:::
"""


CONTEXT_WINDOW = _ContextWindow(
    key=DefinitionKey(
        name="context window",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("context length", "context size"),
)

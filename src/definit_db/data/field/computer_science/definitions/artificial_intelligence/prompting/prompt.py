from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.instruction import INSTRUCTION


class _Prompt(Definition):
    def _get_content(self) -> str:
        return f"""
A prompt is the {INPUT_DATA.key.get_reference(phrase="input")} text that is given to a language model to get
a completion. It forms the beginning of the {CONTEXT.key.get_reference()}: the model reads the
{TOKEN.key.get_reference(phrase="tokens")} of the prompt and continues from there. A prompt can be a
question, an {INSTRUCTION.key.get_reference()}, a piece of text to process, or a combination of them, and it
largely determines what the model writes.

---

Given the prompt `Write a one-sentence description of a rainy day.`, a model generates a sentence about rain.
Given the prompt `Write a one-sentence description of a rainy day. Answer in the style of a pirate.`, the same
model generates a very different sentence. The model did not change; only the prompt did.
"""


PROMPT = _Prompt(
    key=DefinitionKey(
        name="prompt",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("LLM prompt",),
)

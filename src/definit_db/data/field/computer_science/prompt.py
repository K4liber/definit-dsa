from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.output import OUTPUT


class _Prompt(Definition):
    forms = (
        "prompts",
        "prompting",
    )

    plain_mentions = (
        "combination",
        "process",
    )

    def _get_content(self) -> str:
        return f"""
A prompt is the {INPUT_DATA.key.get_reference(phrase="input")} text that is given to a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} to get
a {COMPLETION.key.get_reference(phrase="completion")}. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
reads the
{TOKEN.key.get_reference(phrase="tokens")} of the prompt and continues from there. A prompt can be a
question, an {INSTRUCTION.key.get_reference()}, a piece of text to process, or a combination of them, and it
largely determines what the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} writes.

---

Given the prompt `Write a one-sentence description of a rainy day.`, a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} generates a sentence about rain.
Given the prompt `Write a one-sentence description of a rainy day. Answer in the style of a pirate.`, the same
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} generates a very different sentence. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} did not change; only the prompt did.

:::question
A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} receives the text `Write a poem` and produces a {COMPLETION.key.get_reference(phrase="completion")}. Which option best classifies the {INPUT_DATA.key.get_reference(phrase="input")} text?
- A) The {OUTPUT.key.get_reference(phrase="output")} text of a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
- B) A {TOKEN.key.get_reference(phrase="token")} id
- C) A printed score
- D) The {INPUT_DATA.key.get_reference(phrase="input")} text given to a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} to get a {COMPLETION.key.get_reference(phrase="completion")}
Correct: D
:::
"""


PROMPT = _Prompt(
    key=DefinitionKey(
        name="prompt",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("LLM prompt",),
)

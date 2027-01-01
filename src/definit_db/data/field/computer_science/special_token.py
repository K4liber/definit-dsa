from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.stop_sequence import STOP_SEQUENCE
from definit_db.data.field.computer_science.text_generation import TEXT_GENERATION
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.computer_science.tokenizer import TOKENIZER
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.computer_science.vocabulary import VOCABULARY


class _SpecialToken(Definition):
    forms = ("special tokens",)

    plain_mentions = ("meaning",)

    def _get_content(self) -> str:
        return f"""
A special token is a {TOKEN.key.get_reference()} that does not come from the text itself but has a fixed meaning for a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}. It marks things such as the beginning or the end of a text,
the end of a {PROMPT.key.get_reference()}, or the end of a {COMPLETION.key.get_reference()}. Special tokens belong to
the {VOCABULARY.key.get_reference()} like any other {TOKEN.key.get_reference(phrase="token")}, but the
{TOKENIZER.key.get_reference()} never splits them into smaller pieces and never builds them from the letters
of a text.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} uses the special token `[END]` to mark the end of a
text. During {TRAINING.key.get_reference(phrase="training")}, the
{TOKEN.key.get_reference(phrase="token")} is placed after every {TRAINING.key.get_reference(phrase="training")} text.
When the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} produces `[END]` during
{TEXT_GENERATION.key.get_reference(phrase="text generation")}, the
{APPLICATION.key.get_reference(phrase="application")} stops the
{TEXT_GENERATION.key.get_reference(phrase="generation")} and removes the {TOKEN.key.get_reference(phrase="token")} from
the {COMPLETION.key.get_reference(phrase="completion")}. `[END]` works as a
{STOP_SEQUENCE.key.get_reference(phrase="stop sequence")} that the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} has learned to produce.

:::question
When a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} produces [END], what should the {APPLICATION.key.get_reference(phrase="application")} do?
- A) Continue {TEXT_GENERATION.key.get_reference(phrase="text generation")}
- B) Stop {TEXT_GENERATION.key.get_reference(phrase="generation")} and remove the {TOKEN.key.get_reference(phrase="token")} from the {COMPLETION.key.get_reference(phrase="completion")}
- C) Split the {TOKEN.key.get_reference(phrase="token")}
- D) Add a {VOCABULARY.key.get_reference(phrase="vocabulary")}
Correct: B
:::
"""


SPECIAL_TOKEN = _SpecialToken(
    key=DefinitionKey(
        name="special token",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("control token",),
)

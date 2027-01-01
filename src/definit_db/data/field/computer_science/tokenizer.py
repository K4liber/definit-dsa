from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.computer_science.vocabulary import VOCABULARY


class _Tokenizer(Definition):
    forms = ("tokenized",)
    plain_mentions = ("maps",)

    def _get_content(self) -> str:
        return f"""
A tokenizer is the {PROGRAM.key.get_reference()} that splits a text into
{TOKEN.key.get_reference(phrase="tokens")} and maps each {TOKEN.key.get_reference(phrase="token")} to its
number. A
tokenizer is created together with its {VOCABULARY.key.get_reference()} before a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} is {TRAINING.key.get_reference(phrase="trained")}, and the same
tokenizer has
to be used whenever the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is used.

---

Given the text `cat nap`, a tokenizer may return the {TOKEN.key.get_reference(phrase="token")} ids `6849` and `5528`,
the numbers of `cat` and ` nap` in its
{VOCABULARY.key.get_reference(phrase="vocabulary")}. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
that was {TRAINING.key.get_reference(phrase="trained")}
with this tokenizer expects exactly these numbers for this text. Using the
{TOKEN.key.get_reference(phrase="token")} ids
of a different tokenizer would give the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
numbers that do not match the
text.

:::question
In this example, what may the tokenizer return for `cat nap`?
- A) The {TOKEN.key.get_reference(phrase="token")} ids `6849` and `5528`, the numbers of `cat` and ` nap` in its {VOCABULARY.key.get_reference(phrase="vocabulary")}
- B) The letters `c`, `a`, `t`
- C) A single number
- D) The translated text
Correct: A
:::
"""


TOKENIZER = _Tokenizer(
    key=DefinitionKey(
        name="tokenizer",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("tokeniser",),
)

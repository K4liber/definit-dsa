from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.set import SET


class _Vocabulary(Definition):
    plain_mentions = (
        "called",
        "passed",
    )

    def _get_content(self) -> str:
        return f"""
A vocabulary is the fixed {SET.key.get_reference()} of all {TOKEN.key.get_reference(phrase="tokens")} that a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} can read or produce. Each
{TOKEN.key.get_reference(phrase="token")} in the vocabulary has its own number,
called
its {TOKEN.key.get_reference(phrase="token")} id, so every text is given to the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} as a
{SEQUENCE.key.get_reference()} of these numbers. A text can only be represented
if all of its
{TOKEN.key.get_reference(phrase="tokens")} are in the
vocabulary.

---

A vocabulary may contain the 50,000 most common {TOKEN.key.get_reference(phrase="tokens")} of a language,
including `the`, `cat`, `ing` and `,`. The text `the cat` is then represented by the
{TOKEN.key.get_reference(phrase="token")} ids of its two {TOKEN.key.get_reference(phrase="tokens")}, for example `18`
and `2344`. A word that is not in the vocabulary, such as a rare name, cannot be passed to the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} as one piece; it
has to be split into smaller {TOKEN.key.get_reference(phrase="tokens")} that are in the vocabulary.

:::question
In this example, why must all of a text's {TOKEN.key.get_reference(phrase="tokens")} be in the vocabulary?
- A) Because the vocabulary {STORAGE.key.get_reference(phrase="stores")} the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}'s size
- B) Because texts are too long
- C) Because the vocabulary is the fixed {SET.key.get_reference(phrase="set")} of {TOKEN.key.get_reference(phrase="tokens")} the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} can read or produce, each with its own {TOKEN.key.get_reference(phrase="token")} id
- D) Because {TOKEN.key.get_reference(phrase="tokens")} are {RANDOMNESS.key.get_reference(phrase="random")}
Correct: C
:::
"""


VOCABULARY = _Vocabulary(
    key=DefinitionKey(
        name="vocabulary",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("token vocabulary",),
)

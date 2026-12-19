from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE
from definit_db.data.field.mathematics.definitions.fundamental.set import SET


class _Vocabulary(Definition):
    def _get_content(self) -> str:
        return f"""
A vocabulary is the fixed {SET.key.get_reference()} of all {TOKEN.key.get_reference(phrase="tokens")} that a language
model can read or produce. Each {TOKEN.key.get_reference(phrase="token")} in the vocabulary has its own number, called
its {TOKEN.key.get_reference(phrase="token")} id, so every text is given to the model as a
{SEQUENCE.key.get_reference()} of these numbers. A text can only be represented if all of its
{TOKEN.key.get_reference(phrase="tokens")} are in the
vocabulary.

---

A vocabulary may contain the 50,000 most common {TOKEN.key.get_reference(phrase="tokens")} of a language,
including `the`, `cat`, `ing` and `,`. The text `the cat` is then represented by the
{TOKEN.key.get_reference(phrase="token")} ids of its two {TOKEN.key.get_reference(phrase="tokens")}, for example `18`
and `2344`. A word that is not in the vocabulary, such as a rare name, cannot be passed to the model as one piece; it
has to be split into smaller {TOKEN.key.get_reference(phrase="tokens")} that are in the vocabulary.
"""


VOCABULARY = _Vocabulary(
    key=DefinitionKey(
        name="vocabulary",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("token vocabulary",),
)

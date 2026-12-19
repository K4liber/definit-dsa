from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.tokenization import (
    TOKENIZATION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.vocabulary import (
    VOCABULARY,
)
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM


class _Tokenizer(Definition):
    def _get_content(self) -> str:
        return f"""
A tokenizer is the {PROGRAM.key.get_reference()} that performs {TOKENIZATION.key.get_reference()}: it splits a text into
{TOKEN.key.get_reference(phrase="tokens")} and maps each {TOKEN.key.get_reference(phrase="token")} to its number. A
tokenizer is created together with its {VOCABULARY.key.get_reference()} before a language model is trained, and the same
tokenizer has
to be used whenever the model is used.

---

Given the text `cat nap`, a tokenizer may return the {TOKEN.key.get_reference(phrase="token")} ids `6849` and `5528`,
the numbers of `cat` and ` nap` in its {VOCABULARY.key.get_reference(phrase="vocabulary")}. The model that was trained
with this tokenizer expects exactly these numbers for this text. Using the {TOKEN.key.get_reference(phrase="token")} ids
of a different tokenizer would give the model numbers that do not match the
text.
"""


TOKENIZER = _Tokenizer(
    key=DefinitionKey(
        name="tokenizer",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("tokeniser",),
)

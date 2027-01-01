from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.computer_science.tokenization import TOKENIZATION
from definit_db.data.field.computer_science.tokenizer import TOKENIZER
from definit_db.data.field.computer_science.vocabulary import VOCABULARY


class _SubwordTokenization(Definition):
    def _get_content(self) -> str:
        return f"""
Subword tokenization is a {TOKENIZATION.key.get_reference()} that splits words into pieces that are smaller than
words. Frequent words stay whole, and rare words are split into frequent parts. With this method, a
{VOCABULARY.key.get_reference()} of a fixed size can represent many unseen words by combining known parts and can
need fewer {TOKEN.key.get_reference(phrase="tokens")} outside the {VOCABULARY.key.get_reference(phrase="vocabulary")}, but unknown {TOKEN.key.get_reference(phrase="tokens")} can still be needed. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} can recognize related words such as `play`, `player`, and
`playing` through the parts that they share.

---

With subword tokenization, the frequent word `playing` stays one {TOKEN.key.get_reference()}, while the rare
word `unplayable` is split into `un`, `play`, and `able`. All three parts are frequent and already in the
{VOCABULARY.key.get_reference(phrase="vocabulary")}, so the word can be {TOKENIZER.key.get_reference(phrase="tokenized")} although the
{TOKENIZER.key.get_reference()} has never seen it.

:::question
A {TOKENIZER.key.get_reference(phrase="tokenizer")} has never seen `unplayable` but knows the frequent parts `un`, `play`, and `able`. Which option explains the benefit of splitting it?
- A) Known parts can represent many unseen words and need fewer {TOKEN.key.get_reference(phrase="tokens")} outside the {VOCABULARY.key.get_reference(phrase="vocabulary")}, but unknown {TOKEN.key.get_reference(phrase="tokens")} can still be needed
- B) It uses no {VOCABULARY.key.get_reference(phrase="vocabulary")}
- C) It makes texts shorter
- D) It removes rare words
Correct: A
:::
"""


SUBWORD_TOKENIZATION = _SubwordTokenization(
    key=DefinitionKey(
        name="subword tokenization",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("subword tokenisation", "subword splitting"),
)

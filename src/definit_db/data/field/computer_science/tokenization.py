from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.string import STRING
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.computer_science.tokenizer import TOKENIZER
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Tokenization(Definition):
    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
Tokenization is the process of splitting a {STRING.key.get_reference()} into {TOKEN.key.get_reference(phrase="tokens")}.
A {TOKENIZER.key.get_reference()} with fixed rules splits the same text into the same {TOKEN.key.get_reference(phrase="tokens")}, and
joining the {TOKEN.key.get_reference(phrase="tokens")} can give back the original text. A second
{TOKENIZER.key.get_reference(phrase="tokenizer")} can split the same text differently. Tokenization is needed because a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} does not read text directly: it receives a
{SEQUENCE.key.get_reference(phrase="sequence")} of
{TOKEN.key.get_reference(phrase="tokens")}.

---

With one {TOKENIZER.key.get_reference(phrase="tokenizer")}, the text `Don't stop!` may be split into the
{TOKEN.key.get_reference(phrase="tokens")} `Don`, `'t`, ` stop` and `!`. With another
{TOKENIZER.key.get_reference(phrase="tokenizer")}, the same text may be
split differently, for example into `Do`, `n't`, ` stop` and `!`. How a text is split depends on the text and on
the {TOKENIZER.key.get_reference(phrase="tokenizer")}, not on the
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} that reads the
{TOKEN.key.get_reference(phrase="tokens")}.

:::question
A {TOKENIZER.key.get_reference(phrase="tokenizer")} with fixed rules splits the same text identically on every run. Which option explains why?
- A) It uses {RANDOMNESS.key.get_reference(phrase="randomness")}
- B) Its fixed rules give the same {TOKEN.key.get_reference(phrase="tokens")} for the same text
- C) It depends on the weather
- D) It changes every run
Correct: B
:::
"""


TOKENIZATION = _Tokenization(
    key=DefinitionKey(
        name="tokenization",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("tokenisation",),
)

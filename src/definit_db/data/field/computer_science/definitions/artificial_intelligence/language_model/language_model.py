from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.mathematics.definitions.fundamental.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.definitions.fundamental.probability import PROBABILITY
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _LanguageModel(Definition):
    def _get_content(self) -> str:
        return f"""
A language model is a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} that assigns a
{PROBABILITY.key.get_reference()} to a {SEQUENCE.key.get_reference()} of {TOKEN.key.get_reference(phrase="tokens")}.
Given the beginning of a text, it produces a {DISTRIBUTION.key.get_reference()} over the
{TOKEN.key.get_reference(phrase="tokens")} that may come next. A language model learns the regularities of a language
and of the knowledge expressed in texts, which lets it judge how likely a piece of text is and to continue a text in a
plausible way.

---

Given the text `The capital of France is`, a language model assigns a high
{PROBABILITY.key.get_reference(phrase="probability")} to ` Paris` as the next {TOKEN.key.get_reference(phrase="token")},
and a very low {PROBABILITY.key.get_reference(phrase="probability")} to {TOKEN.key.get_reference(phrase="tokens")} such
as ` banana`. For a complete sentence, it can score how natural the sentence is: `I ate an apple` gets a higher
{PROBABILITY.key.get_reference(phrase="probability")} than `I ate a song`.
"""


LANGUAGE_MODEL = _LanguageModel(
    key=DefinitionKey(
        name="language model",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("LM",),
)

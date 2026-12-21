from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.vocabulary import (
    VOCABULARY,
)
from definit_db.data.field.mathematics.definitions.computation.computation import COMPUTATION
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.fundamental.probability import PROBABILITY


class _Logit(Definition):
    forms = ("logits",)

    plain_mentions = ("means",)

    def _get_content(self) -> str:
        return f"""
A logit is the raw score that a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} gives to one possible
{OUTPUT.key.get_reference(phrase="output")} before the scores are turned into
{PROBABILITY.key.get_reference(phrase="probabilities")}. For
a {LANGUAGE_MODEL.key.get_reference(phrase="language model")}, there is one logit for every {TOKEN.key.get_reference()}
in the {VOCABULARY.key.get_reference()}: a higher logit means that the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} considers the
{TOKEN.key.get_reference(phrase="token")} more likely to come next. Logits are plain
{NUMBER.key.get_reference(phrase="numbers")}, positive or negative, and on their own they are not
{PROBABILITY.key.get_reference(phrase="probabilities")}.

---

After the text `The capital of France is`, a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} may {COMPUTATION.key.get_reference(phrase="compute")}
the logits 9.2 for ` Paris`, 6.1 for ` France` and -3.4
for ` banana`. The scores only tell which {TOKEN.key.get_reference(phrase="token")} is more likely than which other
{TOKEN.key.get_reference(phrase="token")}; they are turned into
{PROBABILITY.key.get_reference(phrase="probabilities")} that add up to 1 afterwards.
"""


LOGIT = _Logit(
    key=DefinitionKey(
        name="logit",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("logit score",),
)

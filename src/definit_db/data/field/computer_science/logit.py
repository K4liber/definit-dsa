from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.computer_science.vocabulary import VOCABULARY
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.probability import PROBABILITY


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
numbers, positive or negative, and on their own they are not
{PROBABILITY.key.get_reference(phrase="probabilities")}.

---

After the text `The capital of France is`, a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} may {COMPUTATION.key.get_reference(phrase="compute")}
the logits 9.2 for ` Paris`, 6.1 for ` France` and -3.4
for ` banana`. The scores only tell which {TOKEN.key.get_reference(phrase="token")} is more likely than which other
{TOKEN.key.get_reference(phrase="token")}; they are turned into
{PROBABILITY.key.get_reference(phrase="probabilities")} that add up to 1 afterwards.

:::question
Before scores are turned into {PROBABILITY.key.get_reference(phrase="probabilities")}, a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} assigns 9.2 to one possible {OUTPUT.key.get_reference(phrase="output")}. Which option best classifies this score?
- A) A {PROBABILITY.key.get_reference(phrase="probability")} between 0 and 1
- B) A {TOKEN.key.get_reference(phrase="token")} id
- C) A printed score
- D) A raw score a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} gives to one possible {OUTPUT.key.get_reference(phrase="output")} before scores are turned into {PROBABILITY.key.get_reference(phrase="probabilities")}
Correct: D
:::
"""


LOGIT = _Logit(
    key=DefinitionKey(
        name="logit",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("logit score",),
)

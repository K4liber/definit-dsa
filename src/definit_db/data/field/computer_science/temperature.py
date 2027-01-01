from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.logit import LOGIT
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.sampling import SAMPLING
from definit_db.data.field.computer_science.softmax import SOFTMAX
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.probability import PROBABILITY
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.result import RESULT


class _Temperature(Definition):
    plain_mentions = (
        "leaves",
        "setting",
    )

    def _get_content(self) -> str:
        return f"""
Temperature is a setting that controls how {RANDOMNESS.key.get_reference(phrase="random")}
{SAMPLING.key.get_reference()} is. Before the
{LOGIT.key.get_reference(phrase="logits")} are turned into {PROBABILITY.key.get_reference(phrase="probabilities")}, they
are divided by the temperature, and the {SOFTMAX.key.get_reference()} is applied to the
{RESULT.key.get_reference(phrase="result")}. A low temperature
sharpens the {DISTRIBUTION.key.get_reference()}: almost all {PROBABILITY.key.get_reference(phrase="probability")} goes
to the {TOKEN.key.get_reference(phrase="tokens")} with the highest {LOGIT.key.get_reference(phrase="logits")}. A
high temperature flattens the
{DISTRIBUTION.key.get_reference(phrase="distribution")}: the {PROBABILITY.key.get_reference(phrase="probabilities")} of
less likely {TOKEN.key.get_reference(phrase="tokens")} grow. A temperature of 1 leaves the
{PROBABILITY.key.get_reference(phrase="probabilities")} of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} unchanged.

---

For the scores (2, 1, 0), the {PROBABILITY.key.get_reference(phrase="probabilities")} are approximately:

Temperature 0.5: scores (4, 2, 0), {PROBABILITY.key.get_reference(phrase="probabilities")} (0.87, 0.12, 0.02)

Temperature 1: scores (2, 1, 0), {PROBABILITY.key.get_reference(phrase="probabilities")} (0.67, 0.24, 0.09)

Temperature 2: scores (1, 0.5, 0), {PROBABILITY.key.get_reference(phrase="probabilities")} (0.51, 0.31, 0.19)

At a low temperature, {SAMPLING.key.get_reference(phrase="sampling")} almost always selects the first
{TOKEN.key.get_reference(phrase="token")}; at a high
temperature, the other
{TOKEN.key.get_reference(phrase="tokens")} are selected much more often.

:::question
At a low temperature, one {TOKEN.key.get_reference(phrase="token")} gets {PROBABILITY.key.get_reference(phrase="probability")} 0.97 and the others share 0.03. Which option describes the {DISTRIBUTION.key.get_reference(phrase="distribution")}?
- A) Sharpens it: almost all {PROBABILITY.key.get_reference(phrase="probability")} goes to the {TOKEN.key.get_reference(phrase="tokens")} with the highest {LOGIT.key.get_reference(phrase="logits")}
- B) Flattens it
- C) Makes it uniform
- D) Reverses it
Correct: A
:::
"""


TEMPERATURE = _Temperature(
    key=DefinitionKey(
        name="temperature",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("sampling temperature",),
)

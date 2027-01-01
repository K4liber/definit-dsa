from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.logit import LOGIT
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.exponential import EXPONENTIAL
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.probability import PROBABILITY
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.vector import VECTOR


class _Softmax(Definition):
    def _get_content(self) -> str:
        return f"""
The softmax is a {FUNCTION.key.get_reference()} that turns a {VECTOR.key.get_reference()} of scores into a
{DISTRIBUTION.key.get_reference()}. Each score is replaced by the
{EXPONENTIAL.key.get_reference(phrase="exponential")} of the score, divided by the sum
of the {EXPONENTIAL.key.get_reference(phrase="exponentials")} of all the scores. The
{RESULT.key.get_reference(phrase="results")} are positive values between
0 and 1 that add up to 1, in
the same {ORDER.key.get_reference(phrase="order")} as the scores. A
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} applies the softmax to its
{LOGIT.key.get_reference(phrase="logits")} to get the {PROBABILITY.key.get_reference(phrase="probabilities")} of
the next {TOKEN.key.get_reference(phrase="token")}.

---

For the scores (2, 1, 0), the {EXPONENTIAL.key.get_reference(phrase="exponentials")} are approximately (7.39, 2.72,
1.00), and their sum is 11.11.

The softmax is therefore approximately (0.67, 0.24, 0.09).

The highest score gets the largest {PROBABILITY.key.get_reference(phrase="probability")}, and the three
{PROBABILITY.key.get_reference(phrase="probabilities")} add up to 1.

:::question
What does the softmax function produce from a {VECTOR.key.get_reference(phrase="vector")} of scores?
- A) Positive values between 0 and 1 that add up to 1, in the same {ORDER.key.get_reference(phrase="order")} as the scores
- B) Negative values
- C) {INTEGER.key.get_reference(phrase="Integers")}
- D) A {VECTOR.key.get_reference(phrase="vector")} in reverse {ORDER.key.get_reference(phrase="order")}
Correct: A
:::
"""


SOFTMAX = _Softmax(
    key=DefinitionKey(
        name="softmax",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("softmax function",),
)

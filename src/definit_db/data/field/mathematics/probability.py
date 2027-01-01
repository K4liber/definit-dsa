from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.metric import METRIC
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.outcome import OUTCOME
from definit_db.data.field.mathematics.probability_event import PROBABILITY_EVENT
from definit_db.data.field.mathematics.set import SET


class _Probability(Definition):
    forms = ("probabilities",)

    plain_mentions = (
        "bag",
        "P",
    )

    def _get_content(self) -> str:
        return f"""
Probability is a {METRIC.key.get_reference(phrase="measure")} that quantifies the likelihood of
{ITEM.key.get_reference(phrase="elements")} in a {SET.key.get_reference("set")} 
or {PROBABILITY_EVENT.key.get_reference(phrase="events")}, typically expressed as a number between 0 and 1.
Probabilities indicate
how likely different {OBJECT.key.get_reference(phrase="objects")} or {OUTCOME.key.get_reference(phrase="outcomes")} are to occur.

---

A bag contains 3 red balls and 2 blue balls (5 total). The probability of each {OUTCOME.key.get_reference()} when
one ball is drawn:

P(red)  = 3/5 = 0.6

P(blue) = 2/5 = 0.4

P(green) = 0   (impossible — no green balls)

P(red or blue) = 1 (certain — every ball is one of the two)

All probabilities lie in [0, 1] and the probabilities of all possible {OUTCOME.key.get_reference(phrase="outcomes")} sum to 1.

:::question
A bag contains 4 red balls and 1 blue ball. If one ball is drawn, what is P(blue)?
- A) 1/4
- B) 1/5 = 0.2
- C) 4/5 = 0.8
- D) 0
Correct: B
:::
"""


PROBABILITY = _Probability(
    key=DefinitionKey(
        name="probability",
        field=FieldName.MATHEMATICS,
    )
)

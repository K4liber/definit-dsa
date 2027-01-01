from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.outcome import OUTCOME
from definit_db.data.field.mathematics.probability import PROBABILITY
from definit_db.data.field.mathematics.probability_event import PROBABILITY_EVENT


class _ConditionalProbability(Definition):
    forms = ("conditional probabilities",)

    plain_mentions = (
        "P",
        "unconditional",
    )

    def _get_content(self) -> str:
        return f"""
The {PROBABILITY.key.get_reference()} of an {PROBABILITY_EVENT.key.get_reference(phrase="event")} A
occurring given that another {PROBABILITY_EVENT.key.get_reference(phrase="event")} B has occurred.

It is typically written as P(A | B).

---

Rolling a fair six-sided die, let A be "the roll is 4" and B be "the roll is even" (2, 4, or 6).

The unconditional {PROBABILITY.key.get_reference()} of A is 1/6, since only one of the six faces is a 4.
Once it is known that B has occurred, only 3 {OUTCOME.key.get_reference(phrase="outcomes")} remain possible (2, 4, 6), and 1 of them is a 4, so
P(A | B) = 1/3 — higher than the unconditional 1/6, because knowing B narrowed down the possible {OUTCOME.key.get_reference(phrase="outcomes")}.

:::question
Rolling a fair six-sided die, let A be "the roll is even" and B be "the roll is greater than 3". What is P(A | B)?
- A) 1/6
- B) 1/3
- C) 1/2
- D) 2/3
Correct: D
:::
"""


CONDITIONAL_PROBABILITY = _ConditionalProbability(
    key=DefinitionKey(
        name="conditional probability",
        field=FieldName.MATHEMATICS,
    )
)

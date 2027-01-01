from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.outcome import OUTCOME
from definit_db.data.field.mathematics.probability import PROBABILITY
from definit_db.data.field.mathematics.probability_event import PROBABILITY_EVENT


class _Randomness(Definition):
    forms = ("random",)

    plain_mentions = (
        "modeled",
        "P",
        "process",
    )

    def _get_content(self) -> str:
        return f"""
Randomness is the quality of an {OUTCOME.key.get_reference()},
{PROBABILITY_EVENT.key.get_reference(phrase="event")}, or process that cannot be predicted with certainty.
In mathematics, randomness is modeled using {PROBABILITY.key.get_reference(phrase="probabilities")} and 
{DISTRIBUTION.key.get_reference(phrase="distributions")}: individual {OUTCOME.key.get_reference(phrase="outcomes")} may be uncertain, while their
long-run behavior can still have a precise mathematical description.

---

A fair coin flip is random: no individual {OUTCOME.key.get_reference()} (heads or tails) can be predicted with certainty. Yet the process is
not without structure — its {DISTRIBUTION.key.get_reference(phrase="distribution")} is fully described by:

P(heads) = 0.5
P(tails) = 0.5

Flipping the coin 10 times might produce: H T H H T T H T T H (unpredictable in advance).
Flipping it 1,000,000 times will produce heads approximately 500,000 times — the randomness of
individual {OUTCOME.key.get_reference(phrase="outcomes")} averages out to a predictable long-run behavior.

:::question
In this example, why is a fair coin flip random even though its {DISTRIBUTION.key.get_reference(phrase="distribution")} is known?
- A) Because the {PROBABILITY.key.get_reference(phrase="probabilities")} sum to more than 1
- B) Because the coin has two sides
- C) Because individual {OUTCOME.key.get_reference(phrase="outcomes")} cannot be predicted with certainty, while the long-run behavior is precise
- D) Because the {DISTRIBUTION.key.get_reference(phrase="distribution")} is unknown
Correct: C
:::
"""


RANDOMNESS = _Randomness(
    key=DefinitionKey(
        name="randomness",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["random behavior"],
)

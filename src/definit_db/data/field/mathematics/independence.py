from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.probability import PROBABILITY
from definit_db.data.field.mathematics.probability_event import PROBABILITY_EVENT
from definit_db.data.field.mathematics.relation import RELATION


class _Independence(Definition):
    plain_mentions = ("P",)

    def _get_content(self) -> str:
        return f"""
independence describes a {RELATION.key.get_reference(phrase="relationship")} 
between {PROBABILITY_EVENT.key.get_reference(phrase="events")} where the occurrence of one
{PROBABILITY_EVENT.key.get_reference(phrase="event")} does not change the {PROBABILITY.key.get_reference()} of the
other.

Two {PROBABILITY_EVENT.key.get_reference(phrase="events")} A and B are independent if P(A and B) = P(A) * P(B).

---

Flipping a fair coin twice: let A be "heads on the first flip" and B be "heads on the second flip".
P(A) = 1/2 and P(B) = 1/2, and since the first flip does not influence the second, P(A and B) = 1/2 * 1/2 = 1/4,
confirming that A and B are independent.

By contrast, rolling a single die, let A be "the roll is even" and B be "the roll is 4". Here P(A and B) = 1/6,
but P(A) * P(B) = 1/2 * 1/6 = 1/12, which is not equal to 1/6 — so A and B are not independent, since knowing the
roll is 4 guarantees that it is also even.

:::question
When are two {PROBABILITY_EVENT.key.get_reference(phrase="events")} A and B independent?
- A) When P(A and B) = 0
- B) When A and B cannot occur at the same time
- C) When P(A) = P(B)
- D) When P(A and B) = P(A) × P(B): the occurrence of one does not change the {PROBABILITY.key.get_reference(phrase="probability")} of the other
Correct: D
:::
"""


INDEPENDENCE = _Independence(
    key=DefinitionKey(
        name="independence",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("statistical independence", "independent events"),
)

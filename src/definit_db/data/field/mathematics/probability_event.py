from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.outcome import OUTCOME
from definit_db.data.field.mathematics.set import SET


class _ProbabilityEvent(Definition):
    forms = ("events",)

    def _get_content(self) -> str:
        return f"""
An event is a {SET.key.get_reference(phrase="set")} of possible {OUTCOME.key.get_reference(phrase="outcomes")}.
It occurs if the actual {OUTCOME.key.get_reference(phrase="outcome")} belongs to that
{SET.key.get_reference(phrase="set")}.

---

When rolling a die, the event of rolling an even number consists of the
{OUTCOME.key.get_reference(phrase="outcomes")} 2, 4 and 6. A roll of 4 makes the event occur.

:::question
For the event "roll is even" with {OUTCOME.key.get_reference(phrase="outcomes")} {{2, 4, 6}}, does a roll of 5 make the event occur?
- A) Yes, on every roll
- B) No, the {OUTCOME.key.get_reference(phrase="outcome")} is not in the {SET.key.get_reference(phrase="set")}
- C) Only when the roll is 1
- D) Yes, because the {SET.key.get_reference(phrase="set")} is empty
Correct: B
:::
"""


PROBABILITY_EVENT = _ProbabilityEvent(
    key=DefinitionKey(name="probability event", field=FieldName.MATHEMATICS),
    aliases=("event",),
)

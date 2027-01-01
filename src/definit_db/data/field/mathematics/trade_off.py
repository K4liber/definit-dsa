from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.outcome import OUTCOME


class _TradeOff(Definition):
    plain_mentions = ("reducing",)

    def _get_content(self) -> str:
        return f"""
A trade-off occurs when a better {OUTCOME.key.get_reference()} in one respect requires accepting
a worse {OUTCOME.key.get_reference()} in another.

---

Choosing a shorter but more expensive route instead of a longer but cheaper route involves a trade-off: reducing
travel time increases the cost, while reducing the cost increases the travel time.

:::question
In this example, why does choosing the shorter route involve a trade-off?
- A) Because a better {OUTCOME.key.get_reference(phrase="outcome")} in one respect (travel time) requires accepting a worse {OUTCOME.key.get_reference(phrase="outcome")} in another (cost)
- B) Because both routes give the same {OUTCOME.key.get_reference(phrase="outcome")} in every respect
- C) Because the shorter route is also cheaper
- D) Because no choice between {OUTCOME.key.get_reference(phrase="outcomes")} is involved
Correct: A
:::
"""


TRADE_OFF = _TradeOff(
    key=DefinitionKey(
        name="trade-off",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["tradeoff"],
)

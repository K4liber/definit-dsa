from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.outcome import OUTCOME


class _TradeOff(Definition):
    plain_mentions = ("reducing",)

    def _get_content(self) -> str:
        return f"""
A trade-off occurs when a better {OUTCOME.key.get_reference()} in one respect requires accepting
a worse {OUTCOME.key.get_reference()} in another.

---

Choosing a shorter but more expensive route instead of a longer but cheaper route involves a trade-off: reducing
travel time increases the cost, while reducing the cost increases the travel time.
"""


TRADE_OFF = _TradeOff(
    key=DefinitionKey(
        name="trade-off",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["tradeoff"],
)

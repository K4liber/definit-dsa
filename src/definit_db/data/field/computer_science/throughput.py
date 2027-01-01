from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.inference import INFERENCE
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.latency import LATENCY
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.trade_off import TRADE_OFF
from definit_db.data.field.mathematics.unit import UNIT


class _Throughput(Definition):
    plain_mentions = ("measured",)

    def _get_content(self) -> str:
        return f"""
Throughput is the number of {UNIT.key.get_reference(phrase="units")} of work that a system completes in
a given time. For the {INFERENCE.key.get_reference()} of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}, throughput is measured in
{TOKEN.key.get_reference(phrase="tokens")} per second, over all requests together. Throughput is raised by
serving many requests at once. This is a {TRADE_OFF.key.get_reference(phrase="trade-off")} with
{LATENCY.key.get_reference()}: the more requests are served at once, the slower each single request is.

---

A server that handles one request at a time produces 500 {TOKEN.key.get_reference(phrase="tokens")} per second. When it
handles 20 requests at once, it produces 2,000 {TOKEN.key.get_reference(phrase="tokens")} per second in total, so its
throughput is four times higher. Each single request then receives about 100 {TOKEN.key.get_reference(phrase="tokens")}
per second, so the {LATENCY.key.get_reference(phrase="latency")} of each request is higher than
before.

:::question
In this example, what {TRADE_OFF.key.get_reference(phrase="trade-off")} does the server illustrate?
- A) Higher throughput comes with higher {LATENCY.key.get_reference(phrase="latency")} for each single request
- B) Higher throughput lowers {LATENCY.key.get_reference(phrase="latency")}
- C) There is no {TRADE_OFF.key.get_reference(phrase="trade-off")}
- D) {LATENCY.key.get_reference(phrase="Latency")} is unrelated
Correct: A
:::
"""


THROUGHPUT = _Throughput(
    key=DefinitionKey(
        name="throughput",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

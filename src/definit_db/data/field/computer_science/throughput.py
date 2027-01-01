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
{TOKEN.key.get_reference(phrase="tokens")} per second, over all requests together. Serving many requests at once can
increase throughput. This is a {TRADE_OFF.key.get_reference(phrase="trade-off")} with {LATENCY.key.get_reference()}: serving
more requests at once can increase {LATENCY.key.get_reference(phrase="latency")}, but it does not always make each single
request slower.

---

A server that handles one request at a time produces 500 {TOKEN.key.get_reference(phrase="tokens")} per second. When it
handles 20 requests at once, it produces 2,000 {TOKEN.key.get_reference(phrase="tokens")} per second in total, so its
throughput is four times higher. The average rate for each single request is then about 100
{TOKEN.key.get_reference(phrase="tokens")} per second, so the {LATENCY.key.get_reference(phrase="latency")} of each request is higher than
before.

:::question
A server handles 20 requests and produces 3,000 {TOKEN.key.get_reference(phrase="tokens")} per second in total. If the total is shared equally among the 20 requests, what rate does each request receive?
- A) 500 {TOKEN.key.get_reference(phrase="tokens")} per second
- B) 150 {TOKEN.key.get_reference(phrase="tokens")} per second
- C) 3,000 {TOKEN.key.get_reference(phrase="tokens")} per second
- D) 20 {TOKEN.key.get_reference(phrase="tokens")} per second
Correct: B
:::
"""


THROUGHPUT = _Throughput(
    key=DefinitionKey(
        name="throughput",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

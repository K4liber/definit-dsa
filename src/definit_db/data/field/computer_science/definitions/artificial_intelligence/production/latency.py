from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.completion import COMPLETION
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.computer_science.definitions.fundamental.hardware import HARDWARE
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER


class _Latency(Definition):
    plain_mentions = ("passes",)

    def _get_content(self) -> str:
        return f"""
Latency is the time that passes between a request and the response to it. For a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}, latency is the time from sending the
{PROMPT.key.get_reference()} to receiving the complete {COMPLETION.key.get_reference()}. Latency grows with the
{NUMBER.key.get_reference(phrase="number")} of {TOKEN.key.get_reference(phrase="tokens")} in the
{PROMPT.key.get_reference(phrase="prompt")} and in the {COMPLETION.key.get_reference(phrase="completion")}, and with the
{NUMBER.key.get_reference(phrase="number")} of requests that the {HARDWARE.key.get_reference()} handles at the
same time.

---

An application sends a {PROMPT.key.get_reference(phrase="prompt")} to a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}. The complete
{COMPLETION.key.get_reference(phrase="completion")} arrives after 3 seconds, so the latency of the request is 3 seconds.
The same request takes longer when the {PROMPT.key.get_reference(phrase="prompt")} is longer or when the
{COMPLETION.key.get_reference(phrase="completion")} has more {TOKEN.key.get_reference(phrase="tokens")}. It takes less
time when the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} runs on faster
{HARDWARE.key.get_reference(phrase="hardware")}.
"""


LATENCY = _Latency(
    key=DefinitionKey(
        name="latency",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

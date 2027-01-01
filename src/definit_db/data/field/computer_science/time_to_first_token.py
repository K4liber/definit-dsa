from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.latency import LATENCY
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.streaming import STREAMING
from definit_db.data.field.computer_science.token import TOKEN


class _TimeToFirstToken(Definition):
    plain_mentions = (
        "measured",
        "passes",
        "processed",
    )

    def _get_content(self) -> str:
        return f"""
Time to first token is the time that passes between sending a {PROMPT.key.get_reference()} to a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} and receiving the first {TOKEN.key.get_reference()} of the
{COMPLETION.key.get_reference()}. Together with the time per {TOKEN.key.get_reference(phrase="token")}, it determines
the {LATENCY.key.get_reference()} of a request. Time to first token is measured with {STREAMING.key.get_reference()},
which delivers the {TOKEN.key.get_reference(phrase="tokens")} one by one. It depends mostly on the size of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} and
on the number of {TOKEN.key.get_reference(phrase="tokens")} in the
{PROMPT.key.get_reference(phrase="prompt")}, because the whole {PROMPT.key.get_reference(phrase="prompt")} has to be
processed before the first {TOKEN.key.get_reference(phrase="token")} can be produced.

---

A request has a {LATENCY.key.get_reference(phrase="latency")} of 3 seconds for a
{COMPLETION.key.get_reference(phrase="completion")} of 300 {TOKEN.key.get_reference(phrase="tokens")}. The first
{TOKEN.key.get_reference(phrase="token")} arrives after 0.8 seconds. This is the time to first token. The remaining 299
{TOKEN.key.get_reference(phrase="tokens")} arrive during the following 2.2 seconds, which is about 136
{TOKEN.key.get_reference(phrase="tokens")} per second.

:::question
In this example, how is time to first token measured?
- A) With {STREAMING.key.get_reference(phrase="streaming")}, which delivers {TOKEN.key.get_reference(phrase="tokens")} one by one
- B) With a stopwatch only
- C) By counting {TOKEN.key.get_reference(phrase="tokens")}
- D) By weighing the server
Correct: A
:::
"""


TIME_TO_FIRST_TOKEN = _TimeToFirstToken(
    key=DefinitionKey(
        name="time to first token",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("TTFT",),
)

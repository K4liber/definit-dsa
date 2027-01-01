from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.agent import AGENT
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.eval_dataset import EVAL_DATASET
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.latency import LATENCY
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.software_system import SOFTWARE_SYSTEM
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.computer_science.tool import TOOL
from definit_db.data.field.computer_science.tool_calling import TOOL_CALLING
from definit_db.data.field.mathematics.call import CALL
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT


class _Tracing(Definition):
    forms = ("trace",)
    plain_mentions = ("path",)

    def _get_content(self) -> str:
        return f"""
Tracing is the recording of everything that happens in one request to a
{SOFTWARE_SYSTEM.key.get_reference(phrase="software system")} that uses a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}: each {PROMPT.key.get_reference()}, each
{COMPLETION.key.get_reference()}, each
{TOOL_CALLING.key.get_reference(phrase="tool call")} with its
{INPUT_DATA.key.get_reference(phrase="input")} and its {OUTPUT.key.get_reference(phrase="output")}, the
number
of {TOKEN.key.get_reference(phrase="tokens")}, the {LATENCY.key.get_reference()}, and the cost. A trace
shows the full path of a request through all of its steps and
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} {CALL.key.get_reference(phrase="calls")}. With a trace,
it is
possible to find the step in which an error occurred, to understand why the system gave an
{OUTPUT.key.get_reference(phrase="output")},
and to collect examples for an {EVAL_DATASET.key.get_reference(phrase="eval dataset")}.

---

A user reports that an {AGENT.key.get_reference()} gave a wrong answer. The team opens the trace of the request. It
shows that the search {TOOL.key.get_reference(phrase="tool")} returned an outdated document in the second step, and
that the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} used this document for
its answer. The trace contains the exact {PROMPT.key.get_reference(phrase="prompt")} of every step, so the team can
reproduce the failure and add the case to the {EVAL_DATASET.key.get_reference(phrase="eval dataset")}.

:::question
To find why an answer was wrong, a team inspects each {PROMPT.key.get_reference(phrase="prompt")}, {COMPLETION.key.get_reference(phrase="completion")}, and {TOOL_CALLING.key.get_reference(phrase="tool call")} one after another. Which option best classifies this record?
- A) The full path of a request through all of its steps and {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} {CALL.key.get_reference(phrase="calls")}: each {PROMPT.key.get_reference(phrase="prompt")}, {COMPLETION.key.get_reference(phrase="completion")}, {TOOL_CALLING.key.get_reference(phrase="tool call")}, {TOKEN.key.get_reference(phrase="token")} count, {LATENCY.key.get_reference(phrase="latency")}, and cost
- B) Only the final answer
- C) Only the cost
- D) The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}'s size
Correct: A
:::
"""


TRACING = _Tracing(
    key=DefinitionKey(
        name="tracing",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("LLM tracing", "LLM observability"),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.system_prompt import SYSTEM_PROMPT
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT


class _Guardrails(Definition):
    forms = ("guardrail",)

    def _get_content(self) -> str:
        return f"""
Guardrails are the rules and checks that an {APPLICATION.key.get_reference(phrase="application")} puts around a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} to keep its {INPUT_DATA.key.get_reference(phrase="input")}
and its {OUTPUT.key.get_reference(phrase="output")} within what is allowed. The {PROGRAM.key.get_reference()} checks
the {PROMPT.key.get_reference()} before
it reaches the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}, and it checks the
{COMPLETION.key.get_reference()} before the
{COMPLETION.key.get_reference(phrase="completion")} is shown to the user. Examples of guardrails are a
{LIST.key.get_reference()} of forbidden topics, a check of the {OUTPUT.key.get_reference(phrase="output")} format, a
filter for personal
{DATA.key.get_reference()}, and a second {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that judges the
{OUTPUT.key.get_reference(phrase="output")}. Guardrails are needed because the behavior of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} cannot be fully controlled with its
{SYSTEM_PROMPT.key.get_reference(phrase="system prompt")} alone.

---

A bank uses a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} for customer support. Before a request reaches
the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}, a guardrail finds account numbers in the
{PROMPT.key.get_reference(phrase="prompt")} and replaces them with a
placeholder. After the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} answers, a second
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} checks whether the answer contains financial advice,
which is not
allowed. An answer that fails the check is blocked, and the customer gets a standard reply instead.

:::question
An {APPLICATION.key.get_reference(phrase="application")} blocks an answer containing financial advice before showing it to a user. Which option best classifies this check?
- A) {MACHINE_LEARNING_MODEL.key.get_reference(phrase="Model")} sizes
- B) New languages
- C) Written contracts
- D) Rules and checks an {APPLICATION.key.get_reference(phrase="application")} puts around a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} to keep its {INPUT_DATA.key.get_reference(phrase="input")} and {OUTPUT.key.get_reference(phrase="output")} within what is allowed
Correct: D
:::
"""


GUARDRAILS = _Guardrails(
    key=DefinitionKey(
        name="guardrails",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("AI guardrails", "LLM guardrails"),
)

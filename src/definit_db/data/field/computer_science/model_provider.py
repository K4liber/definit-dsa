from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.application_programming_interface import APPLICATION_PROGRAMMING_INTERFACE
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.hardware import HARDWARE
from definit_db.data.field.computer_science.inference import INFERENCE
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.token import TOKEN


class _ModelProvider(Definition):
    plain_mentions = (
        "leaves",
        "means",
    )

    def _get_content(self) -> str:
        return f"""
A model provider is a service that makes {MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning models")}
available over a network through an {APPLICATION_PROGRAMMING_INTERFACE.key.get_reference(phrase="API")}.
The provider runs the {INFERENCE.key.get_reference(phrase="inference")} on its own
{HARDWARE.key.get_reference(phrase="hardware")}. An {APPLICATION.key.get_reference(phrase="application")} sends
a {PROMPT.key.get_reference(phrase="prompt")}
to the {APPLICATION_PROGRAMMING_INTERFACE.key.get_reference(phrase="API")} and receives the
{COMPLETION.key.get_reference()}. In this case, the {APPLICATION.key.get_reference(phrase="application")} does not run the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} itself. Using a model provider means that no separate
{HARDWARE.key.get_reference(phrase="hardware")} for {INFERENCE.key.get_reference(phrase="inference")} is needed, but
every request leaves the {APPLICATION.key.get_reference(phrase="application")} and is usually paid for according to the
provider's rules, often per {TOKEN.key.get_reference()}.

---

An {APPLICATION.key.get_reference(phrase="application")} sends the {PROMPT.key.get_reference(phrase="prompt")}
`Translate to French: hello`
to the {APPLICATION_PROGRAMMING_INTERFACE.key.get_reference(phrase="API")} of a model provider.
The provider runs a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} on its own
{HARDWARE.key.get_reference(phrase="hardware")} and returns the
{COMPLETION.key.get_reference(phrase="completion")} `Bonjour`. The
{APPLICATION.key.get_reference(phrase="application")} pays for the
{TOKEN.key.get_reference(phrase="tokens")} of the {PROMPT.key.get_reference(phrase="prompt")} and of the
{COMPLETION.key.get_reference(phrase="completion")}. It does not know on which
{HARDWARE.key.get_reference(phrase="hardware")} the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} runs.

:::question
If the provider changes the {HARDWARE.key.get_reference(phrase="hardware")} used for {INFERENCE.key.get_reference(phrase="inference")}, what must the {APPLICATION.key.get_reference(phrase="application")} change?
- A) Nothing; the {APPLICATION_PROGRAMMING_INTERFACE.key.get_reference(phrase="API")} hides that {HARDWARE.key.get_reference(phrase="hardware")}
- B) Every {PROMPT.key.get_reference(phrase="prompt")}
- C) Its own {HARDWARE.key.get_reference(phrase="hardware")}
- D) It must stop receiving {COMPLETION.key.get_reference(phrase="completions")}
Correct: A
:::
"""


MODEL_PROVIDER = _ModelProvider(
    key=DefinitionKey(
        name="model provider",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("inference provider", "LLM provider"),
)

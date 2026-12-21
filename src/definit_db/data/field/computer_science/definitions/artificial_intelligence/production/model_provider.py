from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.inference import INFERENCE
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


class _ModelProvider(Definition):
    plain_mentions = (
        "leaves",
        "means",
    )

    def _get_content(self) -> str:
        return f"""
A model provider is a service that makes {MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning models")}
available over a network through an API. The provider runs the {INFERENCE.key.get_reference()} on its own
{HARDWARE.key.get_reference()}. An application sends a {PROMPT.key.get_reference()} to the API and receives the
{COMPLETION.key.get_reference()}. The application never runs the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} itself. Using a model provider means that no
{HARDWARE.key.get_reference(phrase="hardware")} for {INFERENCE.key.get_reference(phrase="inference")} is needed, but
every request leaves the application and has to be paid for, usually per {TOKEN.key.get_reference()}.

---

An application sends the {PROMPT.key.get_reference(phrase="prompt")} `Translate to French: hello` to the API of a model
provider. The provider runs a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} on its own
{HARDWARE.key.get_reference(phrase="hardware")} and returns the
{COMPLETION.key.get_reference(phrase="completion")} `Bonjour`. The application pays for the
{TOKEN.key.get_reference(phrase="tokens")} of the {PROMPT.key.get_reference(phrase="prompt")} and of the
{COMPLETION.key.get_reference(phrase="completion")}. It does not know on which
{HARDWARE.key.get_reference(phrase="hardware")} the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} runs.
"""


MODEL_PROVIDER = _ModelProvider(
    key=DefinitionKey(
        name="model provider",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("inference provider", "LLM provider"),
)

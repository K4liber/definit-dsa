from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.model_parameter import MODEL_PARAMETER
from definit_db.data.field.computer_science.neural_network import NEURAL_NETWORK
from definit_db.data.field.computer_science.neural_network_layer import NEURAL_NETWORK_LAYER


class _NeuralNetworkArchitecture(Definition):
    forms = ("architecture", "architectures")

    plain_mentions = ("units",)

    def _get_content(self) -> str:
        return f"""
The architecture of a {NEURAL_NETWORK.key.get_reference(phrase="neural network")} describes how its
{NEURAL_NETWORK_LAYER.key.get_reference(phrase="layers")} are arranged and connected, including how many units
each contains.

---

Two {NEURAL_NETWORK.key.get_reference(phrase="neural networks")} can have the same architecture but different
{MODEL_PARAMETER.key.get_reference(phrase="weights")}. Adding another
{NEURAL_NETWORK_LAYER.key.get_reference(phrase="layer")} changes the architecture.

:::question
Two {NEURAL_NETWORK.key.get_reference(phrase="neural networks")} differ only in their {MODEL_PARAMETER.key.get_reference(phrase="weights")}. Does their architecture change?
- A) Yes, because the values differ
- B) No, because only the values differ
- C) Yes, because the values are the same
- D) No, because the values are identical
Correct: B
:::
"""


NEURAL_NETWORK_ARCHITECTURE = _NeuralNetworkArchitecture(
    key=DefinitionKey(name="neural network architecture", field=FieldName.COMPUTER_SCIENCE),
)

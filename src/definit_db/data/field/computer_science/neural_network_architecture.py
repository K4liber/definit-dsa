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
In this example, what does adding another {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layer")} change?
- A) Only the {MODEL_PARAMETER.key.get_reference(phrase="weights")}
- B) Nothing
- C) The architecture
- D) The {NEURAL_NETWORK.key.get_reference(phrase="neural network")}'s purpose
Correct: C
:::
"""


NEURAL_NETWORK_ARCHITECTURE = _NeuralNetworkArchitecture(
    key=DefinitionKey(name="neural network architecture", field=FieldName.COMPUTER_SCIENCE),
)

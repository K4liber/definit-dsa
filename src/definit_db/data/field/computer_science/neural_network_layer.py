from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.computation import COMPUTATION


class _NeuralNetworkLayer(Definition):
    forms = ("layer", "layers", "neural network layers")

    plain_mentions = ("units",)

    def _get_content(self) -> str:
        return f"""
A layer is a group of units at the same stage of a {COMPUTATION.key.get_reference(phrase="computation")}.
Together they receive or produce values that other stages can use.

---

In an image task, an early layer may detect lines and a later layer may combine those lines into shapes.

:::question
In this example, what might an early layer and a later layer detect?
- A) Early: lines; later: shapes made from lines
- B) Early: shapes; later: lines
- C) Both detect the same thing
- D) Neither detects anything
Correct: A
:::
"""


NEURAL_NETWORK_LAYER = _NeuralNetworkLayer(
    key=DefinitionKey(name="neural network layer", field=FieldName.COMPUTER_SCIENCE),
)

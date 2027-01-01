from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.model_parameter import MODEL_PARAMETER
from definit_db.data.field.computer_science.neural_network_layer import NEURAL_NETWORK_LAYER
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.transformation import TRANSFORMATION


class _NeuralNetwork(Definition):
    forms = ("neural networks",)

    plain_mentions = (
        "passed",
        "passes",
        "passing",
        "scales",
        "unit",
        "units",
    )

    def _get_content(self) -> str:
        return f"""
A neural network is a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} built from many simple
units organized in {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layers")}. Each unit
{COMPUTATION.key.get_reference(phrase="computes")} a {FUNCTION.key.get_reference()} of the values it receives from
the units
of the previous {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layer")}, and every connection between two units has a
{MODEL_PARAMETER.key.get_reference(phrase="parameter")} (a {MODEL_PARAMETER.key.get_reference(phrase="weight")}) that
scales the value passing through it. The {INPUT_DATA.key.get_reference(phrase="input")} is passed through all the
{NEURAL_NETWORK_LAYER.key.get_reference(phrase="layers")}, and the values of the
{MODEL_PARAMETER.key.get_reference(phrase="weights")}
determine what the network {COMPUTATION.key.get_reference(phrase="computes")}.

---

A small neural network that predicts a house price has one {INPUT_DATA.key.get_reference(phrase="input")} unit (the size
of the house), two units in a hidden {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layer")}, and one
{OUTPUT.key.get_reference(phrase="output")} unit (the price). The
{INPUT_DATA.key.get_reference(phrase="input")} is multiplied by the
{MODEL_PARAMETER.key.get_reference(phrase="weights")} of the connections leading to the hidden units, each hidden unit
{TRANSFORMATION.key.get_reference(phrase="transforms")} the value it receives and passes the {RESULT.key.get_reference(phrase="result")} on, and the
{OUTPUT.key.get_reference(phrase="output")} unit
combines them into the predicted price.
Changing any {MODEL_PARAMETER.key.get_reference(phrase="weight")} changes the prediction.

:::question
In a neural network, what does each connection between two units have?
- A) A {MODEL_PARAMETER.key.get_reference(phrase="parameter")} ({MODEL_PARAMETER.key.get_reference(phrase="weight")}) that scales the value passing through it
- B) A fixed value of 1
- C) No effect on the value
- D) A fixed {INPUT_DATA.key.get_reference(phrase="input")}
Correct: A
:::
"""


NEURAL_NETWORK = _NeuralNetwork(
    key=DefinitionKey(
        name="neural network",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("artificial neural network", "ANN"),
)

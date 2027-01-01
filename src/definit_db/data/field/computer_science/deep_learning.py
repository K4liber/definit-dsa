from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.dataset import DATASET
from definit_db.data.field.computer_science.machine_learning import MACHINE_LEARNING
from definit_db.data.field.computer_science.neural_network import NEURAL_NETWORK
from definit_db.data.field.computer_science.neural_network_layer import NEURAL_NETWORK_LAYER
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.transformation import TRANSFORMATION


class _DeepLearning(Definition):
    plain_mentions = ("edges",)

    def _get_content(self) -> str:
        return f"""
Deep learning is the part of {MACHINE_LEARNING.key.get_reference(phrase="machine learning")} that uses
{NEURAL_NETWORK.key.get_reference(phrase="neural networks")} with many
{NEURAL_NETWORK_LAYER.key.get_reference(phrase="layers")}. Each
{NEURAL_NETWORK_LAYER.key.get_reference(phrase="layer")} {TRANSFORMATION.key.get_reference(phrase="transforms")} the
representation it receives from the previous {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layer")}, so the
network builds increasingly abstract representations of its
{INPUT_DATA.key.get_reference(phrase="input")}: early {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layers")}
capture simple patterns, and deeper {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layers")} combine them
into more complex ones. The representations are learned from {DATA.key.get_reference(phrase="data")} instead of
being designed by hand.

---

In a network that recognizes {OBJECT.key.get_reference(phrase="objects")} in images, the first
{NEURAL_NETWORK_LAYER.key.get_reference(phrase="layers")} may detect edges
and changes in color, the middle
{NEURAL_NETWORK_LAYER.key.get_reference(phrase="layers")} may combine them into shapes such as eyes or wheels, and
the deepest {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layers")} combine the shapes into whole
{OBJECT.key.get_reference(phrase="objects")} such as a face or a car. Nobody defines these features in advance; they
emerge during
{TRAINING.key.get_reference(phrase="training")} on a large
{DATASET.key.get_reference()} of {LABEL.key.get_reference(phrase="labeled")} images.

:::question
An approach learns edges, then shapes, then whole {OBJECT.key.get_reference(phrase="objects")} across many {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layers")}. Which option identifies what distinguishes it?
- A) It uses no {DATA.key.get_reference(phrase="data")}
- B) It only works on images
- C) It requires no {TRAINING.key.get_reference(phrase="training")}
- D) It uses {NEURAL_NETWORK.key.get_reference(phrase="neural networks")} with many {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layers")} that build increasingly abstract representations of the {INPUT_DATA.key.get_reference(phrase="input")}
Correct: D
:::
"""


DEEP_LEARNING = _DeepLearning(
    key=DefinitionKey(
        name="deep learning",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("DL",),
)

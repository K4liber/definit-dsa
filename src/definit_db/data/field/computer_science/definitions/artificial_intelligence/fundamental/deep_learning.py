from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning import (
    MACHINE_LEARNING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.neural_network import (
    NEURAL_NETWORK,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.neural_network_layer import (
    NEURAL_NETWORK_LAYER,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.computer_science.definitions.fundamental.dataset import DATASET
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.object import OBJECT
from definit_db.data.field.mathematics.definitions.fundamental.transformation import TRANSFORMATION
from definit_db.data.field.mathematics.definitions.notations.label import LABEL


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
"""


DEEP_LEARNING = _DeepLearning(
    key=DefinitionKey(
        name="deep learning",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("DL",),
)

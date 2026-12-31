from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.bias import BIAS
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.fundamental.dataset import DATASET
from definit_db.data.field.mathematics.definitions.fundamental.collection import COLLECTION
from definit_db.data.field.mathematics.definitions.notations.label import LABEL


class _TrainingData(Definition):
    def _get_content(self) -> str:
        return f"""
Training data is the {DATASET.key.get_reference()} that a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} is
{TRAINING.key.get_reference(phrase="trained")} on: the {COLLECTION.key.get_reference()} of examples from which the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} learns. The training data determines what the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} can learn. Patterns, errors, and
{BIAS.key.get_reference(phrase="biases")} that are present in
the training data are learned as well, and what is not in the training data cannot be learned from it.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that recognizes cats is
{TRAINING.key.get_reference(phrase="trained")} on 50,000 photos of cats, each
{LABEL.key.get_reference(phrase="labeled")} "cat". All the photos are taken indoors, so the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} learns to connect cats with indoor backgrounds. On a photo of
a cat on a beach it fails, because nothing in its training
data connects a cat with a beach.
"""


TRAINING_DATA = _TrainingData(
    key=DefinitionKey(
        name="training data",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("training set", "training dataset"),
)

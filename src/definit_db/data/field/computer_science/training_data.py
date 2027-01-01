from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bias import BIAS
from definit_db.data.field.computer_science.dataset import DATASET
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.label import LABEL


class _TrainingData(Definition):
    def _get_content(self) -> str:
        return f"""
Training data is the {DATASET.key.get_reference()} that a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} is
{TRAINING.key.get_reference(phrase="trained")} on: the {COLLECTION.key.get_reference()} of examples from which the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} learns. The training data shapes what the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} can learn. Patterns, errors, and
{BIAS.key.get_reference(phrase="biases")} that are present in
the training data can be learned as well, and missing kinds of examples can give wrong answers on unseen cases.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that recognizes cats is
{TRAINING.key.get_reference(phrase="trained")} on 50,000 photos of cats, each
{LABEL.key.get_reference(phrase="labeled")} "cat". All the photos are taken indoors, so the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} learns to connect cats with indoor backgrounds. On a photo of
a cat on a beach it can fail because its training data contains no example of a cat on a beach.

:::question
All cat photos are indoors, and the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} fails on a cat at the beach. Which option explains what the training data determines?
- A) Training data shapes what the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} can learn; patterns, errors, and {BIAS.key.get_reference(phrase="biases")} present in it can be learned, and missing examples can give wrong answers on unseen cases
- B) Because training data is always correct
- C) Because {MACHINE_LEARNING_MODEL.key.get_reference(phrase="models")} are too small
- D) Because of the {DATASET.key.get_reference(phrase="dataset")} size
Correct: A
:::
"""


TRAINING_DATA = _TrainingData(
    key=DefinitionKey(
        name="training data",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("training set", "training dataset"),
)

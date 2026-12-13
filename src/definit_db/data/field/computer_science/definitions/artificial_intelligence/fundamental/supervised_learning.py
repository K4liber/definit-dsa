from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning import (
    MACHINE_LEARNING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.fundamental.dataset import DATASET
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.notations.label import LABEL


class _SupervisedLearning(Definition):
    def _get_content(self) -> str:
        return f"""
Supervised learning is the part of
{MACHINE_LEARNING.key.get_reference(phrase="machine learning")} in which a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} is
{TRAINING.key.get_reference(phrase="trained")} on a {DATASET.key.get_reference()} whose examples are
{LABEL.key.get_reference(phrase="labeled")} with the output that is expected. The model learns how each
{INPUT_DATA.key.get_reference(phrase="input")} is related to its label, and after training it can predict the
label of a new, unseen input. Deciding whether an email is spam and predicting a house price are typical tasks.

---

A spam filter is trained on 10,000 emails, each labeled "spam" or "not spam". The model learns which patterns
occur in which kind of email. When a new email arrives, the model predicts its label: it decides whether the
email is spam, although nobody wrote rules for it.
"""


SUPERVISED_LEARNING = _SupervisedLearning(
    key=DefinitionKey(
        name="supervised learning",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("supervised machine learning",),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.dataset import DATASET
from definit_db.data.field.computer_science.machine_learning import MACHINE_LEARNING
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.output import OUTPUT


class _SupervisedLearning(Definition):
    def _get_content(self) -> str:
        return f"""
Supervised learning is the part of
{MACHINE_LEARNING.key.get_reference(phrase="machine learning")} in which a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} is
{TRAINING.key.get_reference(phrase="trained")} on a {DATASET.key.get_reference()} whose examples are
{LABEL.key.get_reference(phrase="labeled")} with the {OUTPUT.key.get_reference(phrase="output")} that is expected. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} learns how each
{INPUT_DATA.key.get_reference(phrase="input")} is related to its {LABEL.key.get_reference(phrase="label")}, and after
{TRAINING.key.get_reference(phrase="training")} it can predict the {LABEL.key.get_reference(phrase="label")} of a new,
unseen {INPUT_DATA.key.get_reference(phrase="input")}. Deciding whether an email is spam and predicting a house price
are typical tasks.

---

A spam filter is {TRAINING.key.get_reference(phrase="trained")} on 10,000 emails, each
{LABEL.key.get_reference(phrase="labeled")} "spam" or "not spam". The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} learns which patterns occur in which kind of email. When a
new email arrives, the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} predicts its
{LABEL.key.get_reference(phrase="label")}: it decides whether the email is spam, although nobody wrote rules for it.

:::question
Each {TRAINING.key.get_reference(phrase="training")} email has the expected {LABEL.key.get_reference(phrase="label")} `spam` or `not spam`. Which option best classifies this learning?
- A) The {DATASET.key.get_reference(phrase="dataset")} has no {LABEL.key.get_reference(phrase="labels")}
- B) The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} learns by trial and error
- C) The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is {TRAINING.key.get_reference(phrase="trained")} on a {DATASET.key.get_reference(phrase="dataset")} whose examples are {LABEL.key.get_reference(phrase="labeled")} with the expected {OUTPUT.key.get_reference(phrase="output")}
- D) No {TRAINING.key.get_reference(phrase="training")} occurs
Correct: C
:::
"""


SUPERVISED_LEARNING = _SupervisedLearning(
    key=DefinitionKey(
        name="supervised learning",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("supervised machine learning",),
)

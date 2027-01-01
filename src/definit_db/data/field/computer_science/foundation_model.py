from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.fine_tuning import FINE_TUNING
from definit_db.data.field.computer_science.large_language_model import LARGE_LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.model_parameter import MODEL_PARAMETER
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.computer_science.training_data import TRAINING_DATA
from definit_db.data.field.mathematics.set import SET


class _FoundationModel(Definition):
    forms = ("foundation models",)

    def _get_content(self) -> str:
        return f"""
A foundation model is a large
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} that is {TRAINING.key.get_reference(phrase="trained")} on a massive and general
{SET.key.get_reference(phrase="set")}
of {TRAINING_DATA.key.get_reference(phrase="training data")} and can be adapted to many different tasks. It is not built
for one task. The same {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} can be used as it is, or it can be
adapted to a task with little effort, for example with {FINE_TUNING.key.get_reference(phrase="fine-tuning")} or with a
{PROMPT.key.get_reference()}.
{LARGE_LANGUAGE_MODEL.key.get_reference(phrase="Large language models")} are the most common foundation models.

---

One foundation model is used to write summaries, to classify reviews, to answer questions, and to extract names from
documents. For each task, the developers adapt the same {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} with
a small {SET.key.get_reference(phrase="set")} of examples for the task or with a
{PROMPT.key.get_reference(phrase="prompt")}, instead of {TRAINING.key.get_reference(phrase="training")} a
separate {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} for each task from scratch.

:::question
What characterizes a foundation model?
- A) It is built for one task
- B) It cannot be {FINE_TUNING.key.get_reference(phrase="fine-tuned")}
- C) It is a large {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} {TRAINING.key.get_reference(phrase="trained")} on a massive and general {SET.key.get_reference(phrase="set")} of {TRAINING_DATA.key.get_reference(phrase="training data")} that can be adapted to many different tasks
- D) It has no {MODEL_PARAMETER.key.get_reference(phrase="parameters")}
Correct: C
:::
"""


FOUNDATION_MODEL = _FoundationModel(
    key=DefinitionKey(
        name="foundation model",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

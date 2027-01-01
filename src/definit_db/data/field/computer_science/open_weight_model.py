from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.fine_tuning import FINE_TUNING
from definit_db.data.field.computer_science.hardware import HARDWARE
from definit_db.data.field.computer_science.inference import INFERENCE
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.model_parameter import MODEL_PARAMETER
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.computer_science.training_data import TRAINING_DATA


class _OpenWeightModel(Definition):
    plain_mentions = ("called",)

    def _get_content(self) -> str:
        return f"""
An open-weight model is a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} whose
{MODEL_PARAMETER.key.get_reference(phrase="parameters")}, called {MODEL_PARAMETER.key.get_reference(phrase="weights")},
are published. Anyone can download the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} and run the
{INFERENCE.key.get_reference()} on their own {HARDWARE.key.get_reference()}, and the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} can be inspected, changed, and
{FINE_TUNING.key.get_reference(phrase="fine-tuned")} locally. The
{TRAINING_DATA.key.get_reference(phrase="training data")} and the details of the {TRAINING.key.get_reference()}
are usually not published.
This is the difference to a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that is available only as a
service, where the {MODEL_PARAMETER.key.get_reference(phrase="weights")} stay with the provider of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}.

---

A company downloads the {MODEL_PARAMETER.key.get_reference(phrase="weights")} of an
open-{MODEL_PARAMETER.key.get_reference(phrase="weight")}
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} and runs it on its own servers, so that its documents never
leave the company. With a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that is available only as a
service, every request, together with the documents in it, would have to be sent to the provider of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}.

:::question
A company can download {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} {MODEL_PARAMETER.key.get_reference(phrase="parameters")} but not the original {TRAINING_DATA.key.get_reference(phrase="training data")}. Which option best classifies the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}?
- A) {TRAINING_DATA.key.get_reference(phrase="Training data")} is published, {MODEL_PARAMETER.key.get_reference(phrase="weights")} are not
- B) Everything is published
- C) The {MODEL_PARAMETER.key.get_reference(phrase="parameters")} ({MODEL_PARAMETER.key.get_reference(phrase="weights")}) are published; the {TRAINING_DATA.key.get_reference(phrase="training data")} and {TRAINING.key.get_reference(phrase="training")} details usually are not
- D) Nothing is published
Correct: C
:::
"""


OPEN_WEIGHT_MODEL = _OpenWeightModel(
    key=DefinitionKey(
        name="open-weight model",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("open weights model", "open-weight LLM"),
)

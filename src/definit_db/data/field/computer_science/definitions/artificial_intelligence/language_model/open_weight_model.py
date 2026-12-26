from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.inference import INFERENCE
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.model_parameter import (
    MODEL_PARAMETER,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training_data import (
    TRAINING_DATA,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.training.fine_tuning import FINE_TUNING
from definit_db.data.field.computer_science.definitions.fundamental.hardware import HARDWARE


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
"""


OPEN_WEIGHT_MODEL = _OpenWeightModel(
    key=DefinitionKey(
        name="open-weight model",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("open weights model", "open-weight LLM"),
)

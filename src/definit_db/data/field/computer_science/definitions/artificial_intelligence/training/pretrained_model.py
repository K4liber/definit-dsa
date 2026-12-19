from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.inference import INFERENCE
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.large_language_model import (
    LARGE_LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.training.fine_tuning import FINE_TUNING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.training.pretraining import PRETRAINING
from definit_db.data.field.mathematics.definitions.computation.computation import COMPUTATION


class _PretrainedModel(Definition):
    def _get_content(self) -> str:
        return f"""
A pretrained model is a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} that has already
been {TRAINING.key.get_reference(phrase="trained")} and can be used without being
{TRAINING.key.get_reference(phrase="trained")} again. Its {PRETRAINING.key.get_reference()} is finished. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} can be downloaded and used for
{INFERENCE.key.get_reference()} as it is, or it can be adapted to a task with
{FINE_TUNING.key.get_reference(phrase="fine-tuning")}. Using a pretrained model saves the cost of the
{TRAINING.key.get_reference(phrase="training")}, which is very high for
{LARGE_LANGUAGE_MODEL.key.get_reference(phrase="large language models")}.

---

A team needs a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that answers questions about legal documents.
It does not train a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} from scratch, which would take months
and a large amount of {COMPUTATION.key.get_reference(phrase="computation")}. It takes a pretrained
{LANGUAGE_MODEL.key.get_reference(phrase="language model")},
runs it on a few legal questions, and decides whether to fine-tune it on legal documents or to use it as it is.
"""


PRETRAINED_MODEL = _PretrainedModel(
    key=DefinitionKey(
        name="pretrained model",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("pre-trained model",),
)

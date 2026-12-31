from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.model_parameter import (
    MODEL_PARAMETER,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.training.pretraining import PRETRAINING
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.computer_science.definitions.fundamental.dataset import DATASET
from definit_db.data.field.mathematics.definitions.computation.computation import COMPUTATION


class _FineTuning(Definition):
    forms = ("fine-tuned",)

    plain_mentions = (
        "performance",
        "products",
    )

    def _get_content(self) -> str:
        return f"""
Fine-tuning is a {TRAINING.key.get_reference()} that continues the {PRETRAINING.key.get_reference()} of a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} on a
smaller {DATASET.key.get_reference()} of one specific task. The {MODEL_PARAMETER.key.get_reference(phrase="parameters")}
of the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} are changed a little, so that the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} keeps what it learned before and gets better at the task.
Fine-tuning needs much less {DATA.key.get_reference(phrase="data")} and much less {COMPUTATION.key.get_reference()}
than
{PRETRAINING.key.get_reference(phrase="pretraining")}. It is used to improve the performance of a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} on one task, or
to teach it a fixed style or format.

---

A company takes a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} after
{PRETRAINING.key.get_reference(phrase="pretraining")} and fine-tunes it on 5,000 of its own customer emails, each
together with the answer that its support team wrote. After fine-tuning, the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} writes answers in the style of the
company and uses the names of its products, which were not in the {PRETRAINING.key.get_reference(phrase="pretraining")}
{DATA.key.get_reference(phrase="data")}.
"""


FINE_TUNING = _FineTuning(
    key=DefinitionKey(
        name="fine-tuning",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("fine tuning", "finetuning"),
)

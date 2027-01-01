from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.dataset import DATASET
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.model_parameter import MODEL_PARAMETER
from definit_db.data.field.computer_science.pretraining import PRETRAINING
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.computation import COMPUTATION


class _FineTuning(Definition):
    forms = ("fine-tuned",)

    plain_mentions = (
        "performance",
        "products",
    )

    def _get_content(self) -> str:
        return f"""
Fine-tuning is a {TRAINING.key.get_reference()} that continues from the {PRETRAINING.key.get_reference()} of a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} on a {DATASET.key.get_reference()} for one specific task, often
a smaller {DATASET.key.get_reference(phrase="dataset")}. It updates some or all {MODEL_PARAMETER.key.get_reference(phrase="parameters")}
of the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} so that the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} gets better at the task.
Fine-tuning often needs less {DATA.key.get_reference(phrase="data")} and less {COMPUTATION.key.get_reference()}
than {PRETRAINING.key.get_reference(phrase="pretraining")}. It is used to improve the performance of a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} on one task, or
to teach it a fixed style or format.

---

A company takes a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} after
{PRETRAINING.key.get_reference(phrase="pretraining")} and fine-tunes it on 5,000 of its own customer emails, each
together with the answer that its support team wrote. After fine-tuning, the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} writes answers in the style of the
company and uses the names of its products, which may not have been in the {PRETRAINING.key.get_reference(phrase="pretraining")}
{DATA.key.get_reference(phrase="data")}.

:::question
A {LANGUAGE_MODEL.key.get_reference(phrase="language model")} is {TRAINING.key.get_reference(phrase="trained")} further on 500 support emails with answers. Which option describes this step?
- A) It continues from {PRETRAINING.key.get_reference(phrase="pretraining")} on a {DATASET.key.get_reference(phrase="dataset")} for one specific task, updating some or all {MODEL_PARAMETER.key.get_reference(phrase="parameters")} for that task
- B) It uses more {DATA.key.get_reference(phrase="data")}
- C) It does not change {MODEL_PARAMETER.key.get_reference(phrase="parameters")}
- D) It starts from scratch
Correct: A
:::
"""


FINE_TUNING = _FineTuning(
    key=DefinitionKey(
        name="fine-tuning",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("fine tuning", "finetuning"),
)

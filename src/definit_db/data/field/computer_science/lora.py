from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.fine_tuning import FINE_TUNING
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.model_parameter import MODEL_PARAMETER
from definit_db.data.field.computer_science.pretrained_model import PRETRAINED_MODEL
from definit_db.data.field.computer_science.pretraining import PRETRAINING
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.matrix import MATRIX
from definit_db.data.field.mathematics.product import PRODUCT
from definit_db.data.field.mathematics.result import RESULT


class _Lora(Definition):
    plain_mentions = (
        "base",
        "leaves",
    )

    def _get_content(self) -> str:
        return f"""
LoRA is a method of {FINE_TUNING.key.get_reference(phrase="fine-tuning")} that leaves the
{MODEL_PARAMETER.key.get_reference(phrase="parameters")} of the
{PRETRAINED_MODEL.key.get_reference(phrase="pretrained model")} unchanged and {TRAINING.key.get_reference(phrase="trains")} only a small
number of new
{MODEL_PARAMETER.key.get_reference(phrase="parameters")}. The new
{MODEL_PARAMETER.key.get_reference(phrase="parameters")} are organized as pairs of small
{MATRIX.key.get_reference(phrase="matrices")}. One pair is added to each part of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that is adapted, and the
{PRODUCT.key.get_reference()} of the two {MATRIX.key.get_reference(phrase="matrices")} changes the
{RESULT.key.get_reference(phrase="result")} of that part.
LoRA needs much less {COMPUTER_MEMORY.key.get_reference(phrase="memory")} for
{TRAINING.key.get_reference(phrase="training")} than a
{FINE_TUNING.key.get_reference(phrase="fine-tuning")} that changes all
{MODEL_PARAMETER.key.get_reference(phrase="parameters")}. It produces a small file that can be attached to the base
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} or exchanged for another one.

---

A base {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} has 7 billion
{MODEL_PARAMETER.key.get_reference(phrase="parameters")}. A LoRA
{FINE_TUNING.key.get_reference(phrase="fine-tuning")} of it adds a small number
of new values, often less than one
percent of the original count, and only these values are {TRAINING.key.get_reference(phrase="trained")}. The {RESULT.key.get_reference(phrase="result")} is
a small file. The base
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} stays
unchanged, and it can be combined with many such files, one for each task.

:::question
How does LoRA fine-tune a {PRETRAINED_MODEL.key.get_reference(phrase="pretrained model")}?
- A) It changes all {MODEL_PARAMETER.key.get_reference(phrase="parameters")}
- B) It increases the {COMPUTER_MEMORY.key.get_reference(phrase="memory")} used by the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
- C) It leaves the {PRETRAINING.key.get_reference(phrase="pretrained")} {MODEL_PARAMETER.key.get_reference(phrase="parameters")} unchanged and {TRAINING.key.get_reference(phrase="trains")} only a small number of new {MODEL_PARAMETER.key.get_reference(phrase="parameters")} organized as pairs of small {MATRIX.key.get_reference(phrase="matrices")}
- D) It {TRAINING.key.get_reference(phrase="trains")} the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} from scratch
Correct: C
:::
"""


LORA = _Lora(
    key=DefinitionKey(
        name="LoRA",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("low-rank adaptation",),
)

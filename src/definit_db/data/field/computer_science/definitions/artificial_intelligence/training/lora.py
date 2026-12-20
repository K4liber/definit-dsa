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
from definit_db.data.field.computer_science.definitions.artificial_intelligence.training.fine_tuning import FINE_TUNING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.training.pretrained_model import (
    PRETRAINED_MODEL,
)
from definit_db.data.field.computer_science.definitions.fundamental.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.mathematics.definitions.fundamental.matrix import MATRIX
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.product import PRODUCT
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT


class _Lora(Definition):
    plain_mentions = (
        "base",
        "leaves",
    )

    def _get_content(self) -> str:
        return f"""
LoRA (low-rank adaptation) is a method of {FINE_TUNING.key.get_reference(phrase="fine-tuning")} that leaves the
{MODEL_PARAMETER.key.get_reference(phrase="parameters")} of the
{PRETRAINED_MODEL.key.get_reference(phrase="pretrained model")} unchanged and {TRAINING.key.get_reference(phrase="trains")} only a small
{NUMBER.key.get_reference(phrase="number")} of new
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
{FINE_TUNING.key.get_reference(phrase="fine-tuning")} of it adds a small {NUMBER.key.get_reference(phrase="number")}
of new values, often less than one
percent of the original count, and only these values are {TRAINING.key.get_reference(phrase="trained")}. The {RESULT.key.get_reference(phrase="result")} is
a small file. The base
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} stays
unchanged, and it can be combined with many such files, one for each task.
"""


LORA = _Lora(
    key=DefinitionKey(
        name="LoRA",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("low-rank adaptation",),
)

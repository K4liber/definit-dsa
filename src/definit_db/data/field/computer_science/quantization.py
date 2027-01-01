from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.floating_point_precision import FLOATING_POINT_PRECISION
from definit_db.data.field.computer_science.hardware import HARDWARE
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.model_parameter import MODEL_PARAMETER
from definit_db.data.field.computer_science.storage import STORAGE


class _Quantization(Definition):
    plain_mentions = (
        "process",
        "reducing",
    )

    def _get_content(self) -> str:
        return f"""
Quantization is the process of reducing the {FLOATING_POINT_PRECISION.key.get_reference(phrase="precision")} of the
numbers in which the {MODEL_PARAMETER.key.get_reference(phrase="parameters")} of a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} are {STORAGE.key.get_reference(phrase="stored")}, for example from 16
{BIT.key.get_reference(phrase="bits")} per value to 8 {BIT.key.get_reference(phrase="bits")} or 4
{BIT.key.get_reference(phrase="bits")}. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} then needs less
{COMPUTER_MEMORY.key.get_reference(phrase="memory")} and can run faster on supported {HARDWARE.key.get_reference()}, but its
quality may get worse. Quantization makes it possible to run large
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="models")} on {HARDWARE.key.get_reference(phrase="hardware")} that
cannot hold the original {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} with 7 billion
{MODEL_PARAMETER.key.get_reference(phrase="parameters")} needs 14 GB of
{COMPUTER_MEMORY.key.get_reference(phrase="memory")} when each {MODEL_PARAMETER.key.get_reference(phrase="parameter")}
is {STORAGE.key.get_reference(phrase="stored")} as a 16-{BIT.key.get_reference(phrase="bit")} value. With 4-{BIT.key.get_reference(phrase="bit")} quantization
it needs about 3.5 GB, so it fits on a device with 4 GB of {COMPUTER_MEMORY.key.get_reference(phrase="memory")}, while
in this example the quality of its answers changes only slightly.

:::question
A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} {STORAGE.key.get_reference(phrase="stores")} {MODEL_PARAMETER.key.get_reference(phrase="parameters")} with 4 {BIT.key.get_reference(phrase="bits")} instead of 16 and needs less memory. Which option describes what quantization did?
- A) Increases {FLOATING_POINT_PRECISION.key.get_reference(phrase="precision")}
- B) Adds {MODEL_PARAMETER.key.get_reference(phrase="parameters")}
- C) Removes {MODEL_PARAMETER.key.get_reference(phrase="parameters")}
- D) Lowers the {FLOATING_POINT_PRECISION.key.get_reference(phrase="precision")} of the numbers in which {MODEL_PARAMETER.key.get_reference(phrase="parameters")} are {STORAGE.key.get_reference(phrase="stored")}, so the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} needs less memory; it can run faster on supported {HARDWARE.key.get_reference(phrase="hardware")}, and quality may get worse
Correct: D
:::
"""


QUANTIZATION = _Quantization(
    key=DefinitionKey(
        name="quantization",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("model quantization",),
)

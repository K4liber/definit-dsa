from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT


class _ModelParameter(Definition):
    forms = ("parameters", "weights")

    plain_mentions = ("called",)

    def _get_content(self) -> str:
        return f"""
A model parameter is one of the numerical values {STORAGE.key.get_reference(phrase="stored")} inside a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")}. Parameters are adjusted during
{TRAINING.key.get_reference(phrase="training")} and
stay fixed when the {TRAINING.key.get_reference(phrase="trained")} {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is used. Together, the parameters
encode what the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} has learned: they determine exactly how each
{INPUT_DATA.key.get_reference(phrase="input")} is turned into an {OUTPUT.key.get_reference(phrase="output")}. The
number
of parameters of a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is called its size.

---

A simple {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that predicts a house price
as `price = a * size + b` has two parameters: `a` and `b`. {TRAINING.key.get_reference(phrase="Training")} finds the
values of `a` and `b` for which the
predictions fit the known example prices best. Once {TRAINING.key.get_reference(phrase="training")} is finished, `a`
and `b` are fixed, and every prediction is
{COMPUTATION.key.get_reference(phrase="computed")} with the same values.

:::question
When are {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} parameters adjusted, and when do they stay fixed?
- A) Adjusted during use, fixed during {TRAINING.key.get_reference(phrase="training")}
- B) Always changing
- C) Adjusted during {TRAINING.key.get_reference(phrase="training")}, fixed when the {TRAINING.key.get_reference(phrase="trained")} {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is used
- D) Never changing
Correct: C
:::
"""


MODEL_PARAMETER = _ModelParameter(
    key=DefinitionKey(
        name="model parameter",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("parameter", "weight"),
)

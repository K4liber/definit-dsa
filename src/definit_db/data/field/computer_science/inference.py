from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.model_parameter import MODEL_PARAMETER
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT


class _Inference(Definition):
    plain_mentions = (
        "process",
        "square",
    )

    def _get_content(self) -> str:
        return f"""
Inference is the process of running a {TRAINING.key.get_reference(phrase="trained")}
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} on new
{INPUT_DATA.key.get_reference(phrase="input")} to produce its {OUTPUT.key.get_reference(phrase="output")}. Unlike
{TRAINING.key.get_reference()}, inference
does not change the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}: its
{MODEL_PARAMETER.key.get_reference(phrase="parameters")} stay fixed, and the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} only applies what it has learned. Inference is a
{COMPUTATION.key.get_reference()} that is repeated for every new {INPUT_DATA.key.get_reference(phrase="input")} the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is given.

---

After {TRAINING.key.get_reference(phrase="training")}, the house price
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is used for inference. Given a new house of 80 square meters,
running the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} with its fixed
{MODEL_PARAMETER.key.get_reference(phrase="parameters")} `a` and `b` returns one
predicted price. No examples and no error measurement are involved: the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is simply evaluated on the
{INPUT_DATA.key.get_reference(phrase="input")}.

:::question
A {TRAINING.key.get_reference(phrase="trained")} {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} predicts a price for a new house and its {MODEL_PARAMETER.key.get_reference(phrase="parameters")} remain unchanged. Which option best classifies this step?
- A) Inference changes the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}'s {MODEL_PARAMETER.key.get_reference(phrase="parameters")}
- B) A new language
- C) They are identical
- D) Inference runs the {TRAINING.key.get_reference(phrase="trained")} {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} on new {INPUT_DATA.key.get_reference(phrase="input")} without changing it; {MODEL_PARAMETER.key.get_reference(phrase="parameters")} stay fixed
Correct: D
:::
"""


INFERENCE = _Inference(
    key=DefinitionKey(
        name="inference",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("model inference",),
)

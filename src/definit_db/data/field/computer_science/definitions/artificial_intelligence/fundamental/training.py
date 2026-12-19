from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.model_parameter import (
    MODEL_PARAMETER,
)
from definit_db.data.field.computer_science.definitions.fundamental.dataset import DATASET
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.objective_function import OBJECTIVE_FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT


class _Training(Definition):
    def _get_content(self) -> str:
        return f"""
Training is the process of adjusting the {MODEL_PARAMETER.key.get_reference(phrase="parameters")} of a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} using a {DATASET.key.get_reference()}, so
that the {OUTPUT.key.get_reference(phrase="outputs")} of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} get closer to the desired ones. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} makes predictions for examples from the
{DATASET.key.get_reference(phrase="dataset")}, the error of the predictions is measured with a
{FUNCTION.key.get_reference(phrase="function")} to be minimized
(an {OBJECTIVE_FUNCTION.key.get_reference(phrase="objective function")} called a loss
{FUNCTION.key.get_reference(phrase="function")}), and the
{MODEL_PARAMETER.key.get_reference(phrase="parameters")} are changed step by step in the direction that reduces this
error.

---

Training the house price {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} `price = a * size + b` starts with
arbitrary values of `a` and `b`. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} predicts a price for
each house in the {DATASET.key.get_reference(phrase="dataset")}, the predictions are compared with the real prices,
and `a` and `b` are adjusted a little to reduce the total error. After many such steps, the
{MODEL_PARAMETER.key.get_reference(phrase="parameters")} settle on values that fit the examples well.
"""


TRAINING = _Training(
    key=DefinitionKey(
        name="training",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("model training", "machine learning training"),
)

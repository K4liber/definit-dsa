from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.loss_function import (
    LOSS_FUNCTION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.objective_function import OBJECTIVE_FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.fundamental.set import SET


class _Training(Definition):
    forms = (
        "trained",
        "train",
        "trains",
        "retraining",
    )

    plain_mentions = (
        "called",
        "measured",
        "process",
        "reduce",
        "reduces",
    )

    def _get_content(self) -> str:
        return f"""
Training is the process of improving a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} by showing it many examples, so
that the {OUTPUT.key.get_reference(phrase="outputs")} of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} get closer to the desired ones. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} makes predictions for the examples, the error of the predictions
is measured with a
{FUNCTION.key.get_reference(phrase="function")} to be minimized
(an {OBJECTIVE_FUNCTION.key.get_reference(phrase="objective function")} called a
{LOSS_FUNCTION.key.get_reference(phrase="loss function")}), and the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is changed step by step in the direction that reduces this
error.

---

Training the house price {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} `price = a * size + b` starts with
arbitrary values of `a` and `b`. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} predicts a price for
each house in a {SET.key.get_reference(phrase="set")} of examples, the predictions are compared with the real prices,
and `a` and `b` are adjusted a little to reduce the total error. After many such steps, the
values of `a` and `b` settle on a choice that fits the examples well.
"""


TRAINING = _Training(
    key=DefinitionKey(
        name="training",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("model training", "machine learning training"),
)

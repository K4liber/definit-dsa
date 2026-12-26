from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.square import SQUARE


class _LossFunction(Definition):
    forms = ("loss functions",)

    def _get_content(self) -> str:
        return f"""
A loss function assigns a number to the error between a prediction and the desired answer. A lower value
indicates a better prediction according to that {FUNCTION.key.get_reference(phrase="function")}.

---

A loss function can use the {SQUARE.key.get_reference(phrase="square")} of the difference. For a target of 5,
predicting 3 gives `4`, while predicting 6 gives `1`.
"""


LOSS_FUNCTION = _LossFunction(
    key=DefinitionKey(name="loss function", field=FieldName.COMPUTER_SCIENCE),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.square import SQUARE


class _LossFunction(Definition):
    forms = ("loss functions",)

    def _get_content(self) -> str:
        return f"""
A loss function assigns a number to the error between a prediction and the desired answer. A lower value
indicates a better prediction according to that {FUNCTION.key.get_reference(phrase="function")}.

---

A loss function can use the {SQUARE.key.get_reference(phrase="square")} of the difference. For a target of 5,
predicting 3 gives `4`, while predicting 6 gives `1`.

:::question
For a target of 5 and a loss equal to the {SQUARE.key.get_reference(phrase="square")} of the difference, which prediction gives the lower loss: 1 or 2?
- A) 1, with loss 16
- B) 2, with loss 9
- C) Both equal
- D) Neither
Correct: B
:::
"""


LOSS_FUNCTION = _LossFunction(
    key=DefinitionKey(name="loss function", field=FieldName.COMPUTER_SCIENCE),
)

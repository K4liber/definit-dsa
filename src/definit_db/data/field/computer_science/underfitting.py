from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bias import BIAS
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.training_data import TRAINING_DATA


class _Underfitting(Definition):
    forms = ("underfits",)

    def _get_content(self) -> str:
        return f"""
Underfitting occurs when a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} fails to learn important
patterns even in its {TRAINING_DATA.key.get_reference(phrase="training data")}. It can make large errors on both old and new examples.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} predicts the same price for every house even though
prices in the {TRAINING_DATA.key.get_reference(phrase="training data")} grow with size.

:::question
A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} ignores size and predicts nearly the same price for both previous and new houses. Which option best classifies this behavior?
- A) A perfect score
- B) A difficulty with the {TRAINING_DATA.key.get_reference(phrase="training data")} only
- C) {BIAS.key.get_reference(phrase="Bias")}
- D) Underfitting: the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} fails to learn important patterns even in its {TRAINING_DATA.key.get_reference(phrase="training data")}
Correct: D
:::
"""


UNDERFITTING = _Underfitting(
    key=DefinitionKey(name="underfitting", field=FieldName.COMPUTER_SCIENCE),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training_data import (
    TRAINING_DATA,
)


class _Underfitting(Definition):
    forms = ("underfits",)

    def _get_content(self) -> str:
        return f"""
Underfitting occurs when a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} fails to learn important
patterns even in its {TRAINING_DATA.key.get_reference(phrase="training data")}. It can make large errors on both old and new examples.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} predicts the same price for every house even though
prices in the {TRAINING_DATA.key.get_reference(phrase="training data")} grow with size.
"""


UNDERFITTING = _Underfitting(
    key=DefinitionKey(name="underfitting", field=FieldName.COMPUTER_SCIENCE),
)

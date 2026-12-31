from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT


class _Bias(Definition):
    forms = ("biased", "biases", "biasing")
    plain_mentions = ("measured",)

    def _get_content(self) -> str:
        return f"""
Bias occurs when certain {RESULT.key.get_reference(phrase="results")}, choices or groups
are systematically favored over others in a way that distorts what is being represented or measured.

---

A reviewer repeatedly gives higher scores to longer answers even when shorter answers
are equally correct. This is a bias toward length.
"""


BIAS = _Bias(
    key=DefinitionKey(name="bias", field=FieldName.COMPUTER_SCIENCE),
)

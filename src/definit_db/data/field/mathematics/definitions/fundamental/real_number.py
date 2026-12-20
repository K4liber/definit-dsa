from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.integer import INTEGER
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.pi import PI


class _RealNumber(Definition):
    forms = ("real numbers",)

    def _get_content(self) -> str:
        return f"""
A {NUMBER.key.get_reference(phrase="number")} that can represent a
quantity on the continuous {NUMBER.key.get_reference(phrase="number")} line.

---

3, -7, and 0 are real numbers — each is also an {INTEGER.key.get_reference(phrase="integer")}.
0.5 and {PI.key.get_reference(phrase="π")} (≈ 3.14159) are real numbers too, even though neither is an
{INTEGER.key.get_reference(phrase="integer")}.
"""


REAL_NUMBER = _RealNumber(
    key=DefinitionKey(
        name="Real number",
        field=FieldName.MATHEMATICS,
    )
)

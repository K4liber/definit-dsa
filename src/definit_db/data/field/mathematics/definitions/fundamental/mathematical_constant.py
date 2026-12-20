from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.constant import CONSTANT
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.pi import PI


class _MathematicalConstant(Definition):
    def _get_content(self) -> str:
        return f"""
A {CONSTANT.key.get_reference()} whose value follows from a mathematical definition and is therefore the same
everywhere: it does not depend on the situation in which it is used and it does not change over time. Well-known
examples are {PI.key.get_reference(phrase="π")} (≈ 3.14159), e (≈ 2.71828), and the golden ratio (≈ 1.61803).

---

The ratio of a circle's circumference to its diameter is a mathematical constant: it equals
{PI.key.get_reference(phrase="π")} for every circle,
whether the circle is drawn on paper or is the size of a planet. In contrast, the {CONSTANT.key.get_reference()}
"{NUMBER.key.get_reference(phrase="number")} of days in a week" is not a mathematical constant, because its value
comes from a convention and not from
a mathematical definition.
"""


MATHEMATICAL_CONSTANT = _MathematicalConstant(
    key=DefinitionKey(
        name="mathematical constant",
        field=FieldName.MATHEMATICS,
    ),
)

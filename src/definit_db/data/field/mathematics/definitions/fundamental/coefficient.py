from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.constant_factor import CONSTANT_FACTOR
from definit_db.data.field.mathematics.definitions.fundamental.constant import CONSTANT
from definit_db.data.field.mathematics.definitions.fundamental.exponentiation import EXPONENTIATION
from definit_db.data.field.mathematics.definitions.fundamental.expression import EXPRESSION
from definit_db.data.field.mathematics.definitions.fundamental.factor import FACTOR
from definit_db.data.field.mathematics.definitions.fundamental.variable import VARIABLE


class _Coefficient(Definition):
    forms = ("coefficients",)

    def _get_content(self) -> str:
        return f"""
A {CONSTANT.key.get_reference()} that multiplies a {VARIABLE.key.get_reference(phrase="variable")} or another
{FACTOR.key.get_reference()} in an {EXPRESSION.key.get_reference()}.
It is usually a number, and it says how many copies of what it multiplies are taken: in 3x the
coefficient is 3, and in ½y² it is ½.

---

In the {EXPRESSION.key.get_reference()} 4y - 7 the coefficient of y is 4. In 6.022 × 10^23 the coefficient is
6.022: it is the {CONSTANT_FACTOR.key.get_reference(phrase="constant factor")} that multiplies the
{EXPONENTIATION.key.get_reference(phrase="power")} of ten.
"""


COEFFICIENT = _Coefficient(
    key=DefinitionKey(
        name="coefficient",
        field=FieldName.MATHEMATICS,
    ),
)

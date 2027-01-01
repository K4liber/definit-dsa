from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.coefficient import COEFFICIENT
from definit_db.data.field.mathematics.constant import CONSTANT
from definit_db.data.field.mathematics.exponent import EXPONENT
from definit_db.data.field.mathematics.polynomial import POLYNOMIAL
from definit_db.data.field.mathematics.term import TERM
from definit_db.data.field.mathematics.variable import VARIABLE


class _DegreeOfAPolynomial(Definition):
    forms = ("degree", "degrees")

    def _get_content(self) -> str:
        return f"""
For a nonzero {POLYNOMIAL.key.get_reference(phrase="polynomial")} in one
{VARIABLE.key.get_reference(phrase="variable")}, the degree is the largest
{EXPONENT.key.get_reference(phrase="exponent")} with a nonzero
{COEFFICIENT.key.get_reference(phrase="coefficient")} after like {TERM.key.get_reference(phrase="terms")} are
combined.

---

`4x^3 + 2x - 8` has degree 3. A nonzero {CONSTANT.key.get_reference(phrase="constant")} such as 7 has degree 0
because `7 = 7x^0`.

:::question
The degree of a {POLYNOMIAL.key.get_reference(phrase="polynomial")} is the largest {EXPONENT.key.get_reference(phrase="exponent")} with a nonzero {COEFFICIENT.key.get_reference(phrase="coefficient")} after like {TERM.key.get_reference(phrase="terms")} are combined. What is the degree of 4x^3 + 2x - 8?
- A) 1
- B) 2
- C) 3
- D) 8
Correct: C
:::
"""


DEGREE_OF_A_POLYNOMIAL = _DegreeOfAPolynomial(
    key=DefinitionKey(name="degree of a polynomial", field=FieldName.MATHEMATICS),
    aliases=("polynomial degree",),
)

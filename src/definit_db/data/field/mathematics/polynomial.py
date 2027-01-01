from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.coefficient import COEFFICIENT
from definit_db.data.field.mathematics.constant import CONSTANT
from definit_db.data.field.mathematics.exponent import EXPONENT
from definit_db.data.field.mathematics.exponentiation import EXPONENTIATION
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.product import PRODUCT
from definit_db.data.field.mathematics.variable import VARIABLE


class _Polynomial(Definition):
    forms = ("polynomially",)
    plain_mentions = (
        "type",
    )

    def _get_content(self) -> str:
        return f"""
A mathematical {EXPRESSION.key.get_reference()} consisting of {VARIABLE.key.get_reference(phrase="variables")} and
{COEFFICIENT.key.get_reference(phrase="coefficients")}, 
involving only the {OPERATION.key.get_reference("operations")} of addition, subtraction,
{PRODUCT.key.get_reference(phrase="multiplication")}, 
and non-negative {INTEGER.key.get_reference("integer")} {EXPONENTIATION.key.get_reference(phrase="exponentiation")} of
{VARIABLE.key.get_reference(phrase="variables")}. 
A type of {FUNCTION.key.get_reference()} that can be written in the form 
a_n*x^n + a_(n-1)*x^(n-1) + ... + a_1*x + a_0, where the {COEFFICIENT.key.get_reference(phrase="coefficients")} a_i
are {CONSTANT.key.get_reference(phrase="constants")} and n is the largest {EXPONENT.key.get_reference(phrase="exponent")} with a nonzero {COEFFICIENT.key.get_reference(phrase="coefficient")}.

---

3x² + 2x - 5 is a polynomial with highest {EXPONENT.key.get_reference(phrase="exponent")} 2, with {COEFFICIENT.key.get_reference(phrase="coefficients")} a_2=3, a_1=2,
a_0=-5.

Evaluating it at x=4 using the {OPERATION.key.get_reference("operations")} of the definition:

  3(4²) + 2(4) - 5 = 3(16) + 8 - 5 = 48 + 8 - 5 = 51

Non-example: 3/x is not a polynomial because the {EXPONENT.key.get_reference(phrase="exponent")} of x is -1,
which is not a non-negative {INTEGER.key.get_reference("integer")}.

:::question
A polynomial is an {EXPRESSION.key.get_reference(phrase="expression")} involving only addition, subtraction, {PRODUCT.key.get_reference(phrase="multiplication")}, and non-negative {INTEGER.key.get_reference(phrase="integer")} {EXPONENTIATION.key.get_reference(phrase="exponentiation")} of {VARIABLE.key.get_reference(phrase="variables")}. Why is 3/x not a polynomial?
- A) Because it has a {COEFFICIENT.key.get_reference(phrase="coefficient")} of 3
- B) Because it contains a {VARIABLE.key.get_reference(phrase="variable")}
- C) Because the {EXPONENT.key.get_reference(phrase="exponent")} of x is -1, not a non-negative {INTEGER.key.get_reference(phrase="integer")}
- D) Because it uses a {CONSTANT.key.get_reference(phrase="constant")}
Correct: C
:::
"""


POLYNOMIAL = _Polynomial(
    DefinitionKey(name="polynomial", field=FieldName.MATHEMATICS),
    aliases=["polynomial function"],
)

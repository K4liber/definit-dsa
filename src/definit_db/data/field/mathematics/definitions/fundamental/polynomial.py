from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.coefficient import COEFFICIENT
from definit_db.data.field.mathematics.definitions.fundamental.constant import CONSTANT
from definit_db.data.field.mathematics.definitions.fundamental.exponent import EXPONENT
from definit_db.data.field.mathematics.definitions.fundamental.exponentiation import EXPONENTIATION
from definit_db.data.field.mathematics.definitions.fundamental.expression import EXPRESSION
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.integer import INTEGER
from definit_db.data.field.mathematics.definitions.fundamental.operation import OPERATION
from definit_db.data.field.mathematics.definitions.fundamental.product import PRODUCT
from definit_db.data.field.mathematics.definitions.fundamental.variable import VARIABLE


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
"""


POLYNOMIAL = _Polynomial(
    DefinitionKey(name="polynomial", field=FieldName.MATHEMATICS),
    aliases=["polynomial function"],
)

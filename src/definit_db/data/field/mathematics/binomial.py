from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.degree_of_a_polynomial import DEGREE_OF_A_POLYNOMIAL
from definit_db.data.field.mathematics.polynomial import POLYNOMIAL
from definit_db.data.field.mathematics.term import TERM
from definit_db.data.field.mathematics.variable import VARIABLE


class _Binomial(Definition):
    forms = ("binomials",)

    def _get_content(self) -> str:
        return f"""
A binomial is a {POLYNOMIAL.key.get_reference(phrase="polynomial")} with exactly two nonzero
{TERM.key.get_reference(phrase="terms")} after like {TERM.key.get_reference(phrase="terms")} are combined.

---

`x + 3` is a binomial of {DEGREE_OF_A_POLYNOMIAL.key.get_reference(phrase="degree")} 1.
Its two {TERM.key.get_reference(phrase="terms")} are `x` and `3`.

`x + 2x` is not a binomial because it equals `3x`, which has only one {TERM.key.get_reference(phrase="term")}.

:::question
After like {TERM.key.get_reference(phrase="terms")} are combined, which of these is a binomial?
- A) x + 2x
- B) 2x + 3
- C) x + x
- D) 4x
Correct: B
:::
"""


BINOMIAL = _Binomial(
    key=DefinitionKey(name="binomial", field=FieldName.MATHEMATICS),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.exponent import EXPONENT


class _Logarithm(Definition):
    forms = ("logarithms",)
    plain_mentions = ("base",)

    def _get_content(self) -> str:
        return f"""
The logarithm of a positive number x to a positive base b other than 1 is the
{EXPONENT.key.get_reference(phrase="exponent")} y that makes `b^y = x`.

---

The logarithm of 8 to base 2 is 3 because `2^3 = 8`. We write `log_2(8) = 3`.

:::question
The logarithm of a positive number x to a positive base b other than 1 is the {EXPONENT.key.get_reference(phrase="exponent")} y that makes b^y = x. What is the logarithm of 8 to base 2?
- A) 2
- B) 8
- C) 3, because 2^3 = 8
- D) 4
Correct: C
:::
"""


LOGARITHM = _Logarithm(
    key=DefinitionKey(name="logarithm", field=FieldName.MATHEMATICS),
    aliases=("log",),
)

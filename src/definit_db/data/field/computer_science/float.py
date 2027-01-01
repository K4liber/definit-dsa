from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.data_type import DATA_TYPE
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.exponent import EXPONENT
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.pi import PI
from definit_db.data.field.mathematics.real_number import REAL_NUMBER


class _Float(Definition):
    forms = (
        "floating-point number",
        "floating",
    )

    plain_mentions = ("point",)

    def _get_content(self) -> str:
        return f"""
A floating-point {DATA_TYPE.key.get_reference(phrase="data type")} used
to represent an approximation of a {REAL_NUMBER.key.get_reference(phrase="real number")}.

---

A float can hold common values such as 3.14 (an approximation of {PI.key.get_reference(phrase="pi")}) and 2.5, as well
as very large magnitudes such as 6.022e23 and very small ones such as 1.6e-19, since it encodes each value as a sign
{BIT.key.get_reference(phrase="bit")}, an {EXPONENT.key.get_reference(phrase="exponent")},
and its significant {DIGIT.key.get_reference(phrase="digits")}.

:::question
What does a float use to represent a {REAL_NUMBER.key.get_reference(phrase="real number")}?
- A) An exact fraction
- B) An approximation encoded as a sign {BIT.key.get_reference(phrase="bit")}, an {EXPONENT.key.get_reference(phrase="exponent")}, and significant {DIGIT.key.get_reference(phrase="digits")}
- C) A printed value
- D) An {INTEGER.key.get_reference(phrase="integer")}
Correct: B
:::
"""


FLOAT = _Float(
    key=DefinitionKey(
        name="Float",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("single precision", "single-precision float"),
)

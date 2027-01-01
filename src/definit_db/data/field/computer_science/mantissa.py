from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.float import FLOAT
from definit_db.data.field.computer_science.floating_point_precision import FLOATING_POINT_PRECISION
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.exponent import EXPONENT
from definit_db.data.field.mathematics.scientific_notation import SCIENTIFIC_NOTATION


class _Mantissa(Definition):
    plain_mentions = (
        "allocated",
        "limited",
        "scale",
        "sets",
    )

    def _get_content(self) -> str:
        return f"""
Mantissa is the part of a {FLOAT.key.get_reference(phrase="floating-point number")} that
holds its significant {DIGIT.key.get_reference(phrase="digits")}, determining the {FLOATING_POINT_PRECISION.key.get_reference(phrase="precision")} of the value. Together
with a sign and an {EXPONENT.key.get_reference()}, the mantissa encodes the full
number: the {EXPONENT.key.get_reference()} sets the scale (magnitude) while the
mantissa sets the significant {DIGIT.key.get_reference(phrase="digits")} that are kept.

---

In the {SCIENTIFIC_NOTATION.key.get_reference(phrase="scientific notation")} value 6.022 x 10^23, the mantissa is 6.022
and the {EXPONENT.key.get_reference()} is 23. Because a fixed
number of {BIT.key.get_reference(phrase="bits")} is allocated to the mantissa,
only a limited count of significant {DIGIT.key.get_reference(phrase="digits")} can be {STORAGE.key.get_reference(phrase="stored")}; any
{DIGIT.key.get_reference(phrase="digits")} beyond that are rounded away.

:::question
If the mantissa {STORAGE.key.get_reference(phrase="stores")} only 2 significant {DIGIT.key.get_reference(phrase="digits")}, what happens to 4.56?
- A) It stays 4.56
- B) It becomes 4.6
- C) It becomes 4.5
- D) It becomes 456
Correct: B
:::
"""


MANTISSA = _Mantissa(
    key=DefinitionKey(
        name="mantissa",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["significand"],
)

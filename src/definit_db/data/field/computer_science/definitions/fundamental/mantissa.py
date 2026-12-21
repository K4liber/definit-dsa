from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.bit import BIT
from definit_db.data.field.computer_science.definitions.fundamental.float import FLOAT
from definit_db.data.field.computer_science.definitions.fundamental.floating_point_precision import (
    FLOATING_POINT_PRECISION,
)
from definit_db.data.field.computer_science.definitions.fundamental.storage import STORAGE
from definit_db.data.field.mathematics.definitions.fundamental.digit import DIGIT
from definit_db.data.field.mathematics.definitions.fundamental.exponent import EXPONENT
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.notations.scientific_notation import SCIENTIFIC_NOTATION


class _Mantissa(Definition):
    plain_mentions = (
        "allocated",
        "called",
        "limited",
        "scale",
        "sets",
    )

    def _get_content(self) -> str:
        return f"""
Mantissa (also called significand) is the part of a {FLOAT.key.get_reference(phrase="floating-point number")} that
holds its significant {DIGIT.key.get_reference(phrase="digits")}, determining the {FLOATING_POINT_PRECISION.key.get_reference(phrase="precision")} of the value. Together
with a sign and an {EXPONENT.key.get_reference()}, the mantissa encodes the full
{NUMBER.key.get_reference(phrase="number")}: the {EXPONENT.key.get_reference()} sets the scale (magnitude) while the
mantissa sets the significant {DIGIT.key.get_reference(phrase="digits")} that are kept.

---

In the {SCIENTIFIC_NOTATION.key.get_reference(phrase="scientific notation")} value 6.022 x 10^23, the mantissa is 6.022
and the {EXPONENT.key.get_reference()} is 23. Because a fixed
{NUMBER.key.get_reference(phrase="number")} of {BIT.key.get_reference(phrase="bits")} is allocated to the mantissa,
only a limited count of significant {DIGIT.key.get_reference(phrase="digits")} can be {STORAGE.key.get_reference(phrase="stored")}; any
{DIGIT.key.get_reference(phrase="digits")} beyond that are rounded away.
"""


MANTISSA = _Mantissa(
    key=DefinitionKey(
        name="mantissa",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["significand"],
)

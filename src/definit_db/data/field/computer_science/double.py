from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.data_type import DATA_TYPE
from definit_db.data.field.computer_science.float import FLOAT
from definit_db.data.field.computer_science.floating_point_precision import FLOATING_POINT_PRECISION
from definit_db.data.field.computer_science.mantissa import MANTISSA
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.constant import CONSTANT
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.exponent import EXPONENT
from definit_db.data.field.mathematics.pi import PI
from definit_db.data.field.mathematics.real_number import REAL_NUMBER


class _Double(Definition):
    forms = ("doubling",)
    plain_mentions = (
        "allocates",
        "finite",
        "floating",
        "point",
    )

    def _get_content(self) -> str:
        return f"""
Double is a floating-point
{DATA_TYPE.key.get_reference(phrase="data type")} used to represent an approximation of a
{REAL_NUMBER.key.get_reference(phrase="real number")} with finite {FLOATING_POINT_PRECISION.key.get_reference(phrase="precision")}. In many systems, a double provides
more {FLOATING_POINT_PRECISION.key.get_reference(phrase="precision")} than a {FLOAT.key.get_reference(phrase="float")} because it allocates more
{BIT.key.get_reference(phrase="bits")} to its {MANTISSA.key.get_reference(phrase="mantissa")}. Its additional
{EXPONENT.key.get_reference(phrase="exponent")} {BIT.key.get_reference(phrase="bits")} allow larger and smaller values.

---

A 32-{BIT.key.get_reference(phrase="bit")} {FLOAT.key.get_reference(phrase="single-precision float")} typically keeps
about 7 significant decimal {DIGIT.key.get_reference(phrase="digits")}, while a
64-{BIT.key.get_reference(phrase="bit")} double keeps about 15-16. For
example, the {CONSTANT.key.get_reference(phrase="constant")} {PI.key.get_reference(phrase="pi")}
(approximately 3.14159265358979) can be {STORAGE.key.get_reference(phrase="stored")} more
accurately in a double than in a
{FLOAT.key.get_reference(phrase="float")}, because its larger {MANTISSA.key.get_reference(phrase="mantissa")} retains
more significant {BIT.key.get_reference(phrase="bits")}.

:::question
Which option explains why a double is used instead of a {FLOAT.key.get_reference(phrase="float")} for about 15 significant {DIGIT.key.get_reference(phrase="digits")}?
- A) It uses no {EXPONENT.key.get_reference(phrase="exponent")}
- B) It allocates more {BIT.key.get_reference(phrase="bits")} to its {MANTISSA.key.get_reference(phrase="mantissa")}, allowing more significant {DIGIT.key.get_reference(phrase="digits")}; its {EXPONENT.key.get_reference(phrase="exponent")} {BIT.key.get_reference(phrase="bits")} allow larger and smaller values
- C) It {STORAGE.key.get_reference(phrase="stores")} exact values
- D) It uses decimal arithmetic
Correct: B
:::
"""


DOUBLE = _Double(
    key=DefinitionKey(
        name="Double",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("double precision", "double-precision float"),
)

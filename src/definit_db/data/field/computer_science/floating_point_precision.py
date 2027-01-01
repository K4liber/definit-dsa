from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.binary_fractions import BINARY_FRACTIONS
from definit_db.data.field.computer_science.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.computer_science.float import FLOAT
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.exponentiation import EXPONENTIATION
from definit_db.data.field.mathematics.real_number import REAL_NUMBER


class _FloatingPointPrecision(Definition):
    forms = ("precision",)

    plain_mentions = (
        "finite",
        "limited",
    )

    def _get_content(self) -> str:
        return f"""
The limited accuracy with which a {FLOAT.key.get_reference(phrase="floating-point number")} can represent a
{REAL_NUMBER.key.get_reference(phrase="real number")}, which causes rounding errors in
{COMPUTATION.key.get_reference(phrase="computations")}.

Many decimal fractions have no exact finite representation as 
{BINARY_FRACTIONS.key.get_reference(phrase="binary fractions")}. For example, the decimal value 0.1 is a repeating
fraction in {BINARY_REPRESENTATION.key.get_reference(phrase="binary")} (0.0001100110011...), so it cannot be {STORAGE.key.get_reference(phrase="stored")} exactly and is instead held as the nearest
representable approximation.

---

Because 0.1 is {STORAGE.key.get_reference(phrase="stored")} approximately, adding it to itself three times does not produce exactly 0.3:
0.1 + 0.1 + 0.1 = 0.30000000000000004. In contrast, values such as 0.5 and 0.25 are {STORAGE.key.get_reference(phrase="stored")} exactly, because they
are negative {EXPONENTIATION.key.get_reference(phrase="powers")} of two (2^-1 and 2^-2).

:::question
Why can 0.1 not be {STORAGE.key.get_reference(phrase="stored")} exactly as a {FLOAT.key.get_reference(phrase="float")}?
- A) It is too large
- B) A {FLOAT.key.get_reference(phrase="float")} cannot {STORAGE.key.get_reference(phrase="store")} decimals
- C) It is a repeating fraction in {BINARY_REPRESENTATION.key.get_reference(phrase="binary")}, so only the nearest representable approximation is {STORAGE.key.get_reference(phrase="stored")}
- D) It is negative
Correct: C
:::
"""


FLOATING_POINT_PRECISION = _FloatingPointPrecision(
    key=DefinitionKey(
        name="floating-point precision",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

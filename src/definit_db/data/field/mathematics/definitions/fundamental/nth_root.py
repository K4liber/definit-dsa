from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.exponent import EXPONENT
from definit_db.data.field.mathematics.definitions.fundamental.integer import INTEGER


class _NthRoot(Definition):
    def _get_content(self) -> str:
        return f"""
For a positive {INTEGER.key.get_reference()} n, an nth root of x is a number y that gives x
when raised to the {EXPONENT.key.get_reference()} n. That is, y^n = x.

---

For n = 3, an nth root of 8 is 2 because 2^3 = 2 × 2 × 2 = 8.
"""


NTH_ROOT = _NthRoot(
    key=DefinitionKey(
        name="nth root",
        field=FieldName.MATHEMATICS,
    ),
)

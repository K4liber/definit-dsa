from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.nth_root import NTH_ROOT
from definit_db.data.field.mathematics.square import SQUARE


class _SquareRoot(Definition):
    forms = ("square roots",)

    def _get_content(self) -> str:
        return f"""
The square root of a non-negative number x is its non-negative {NTH_ROOT.key.get_reference()} for n = 2.
It is the non-negative number y whose {SQUARE.key.get_reference()} is x.

---

√9  = 3  because 3² = 9

√25 = 5  because 5² = 25

√2  ≈ 1.414 because 1.414² ≈ 2

:::question
What is the non-negative number whose {SQUARE.key.get_reference(phrase="square")} is 49?
- A) 5
- B) 6
- C) 7
- D) 24.5
Correct: C
:::
"""


SQUARE_ROOT = _SquareRoot(
    key=DefinitionKey(
        name="square root",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["sqrt"],
)

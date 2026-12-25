from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _SquareRoot(Definition):
    forms = ("square roots",)

    def _get_content(self) -> str:
        return """
The square root of a non-negative number x is a non-negative
number y such that y² = x.

---

√9  = 3  because 3² = 9

√25 = 5  because 5² = 25

√2  ≈ 1.414 because 1.414² ≈ 2

"""


SQUARE_ROOT = _SquareRoot(
    key=DefinitionKey(
        name="square root",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["sqrt"],
)

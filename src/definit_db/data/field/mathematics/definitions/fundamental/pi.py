from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _Pi(Definition):
    def _get_content(self) -> str:
        return """
The number π is the ratio of a circle's circumference to its diameter. Its value is
approximately 3.14159; its decimal expansion never terminates or repeats.

---

For any circle, dividing the circumference by the diameter always gives the same number
π ≈ 3.14159, regardless of the circle's size. This invariance is what makes π universal rather than a property of any
particular circle.
"""


PI = _Pi(
    key=DefinitionKey(
        name="pi",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["π"],
)

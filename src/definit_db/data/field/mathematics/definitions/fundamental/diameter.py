from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _Diameter(Definition):
    def _get_content(self) -> str:
        return """
The diameter of a circle is the distance straight across it through its center.

---

If the center is 5 units from the circle, the diameter is 5 + 5 = 10 units.
"""


DIAMETER = _Diameter(
    key=DefinitionKey(
        name="diameter",
        field=FieldName.MATHEMATICS,
    ),
)

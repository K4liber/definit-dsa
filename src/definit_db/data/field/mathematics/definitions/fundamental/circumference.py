from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _Circumference(Definition):
    def _get_content(self) -> str:
        return """
The circumference of a circle is the distance once around it.

---

If you walk half the way around a circle and cover 10 units, the circumference is 20 units.
"""


CIRCUMFERENCE = _Circumference(
    key=DefinitionKey(
        name="circumference",
        field=FieldName.MATHEMATICS,
    ),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _Unit(Definition):
    forms = ("units",)

    plain_mentions = ("measuring",)

    def _get_content(self) -> str:
        return """
A unit is a fixed quantity used as a standard for measuring other quantities of the same kind.

---

The second is a unit of time. A wait of 5 seconds is five times as long as a wait of one second.
"""


UNIT = _Unit(
    key=DefinitionKey(
        name="unit",
        field=FieldName.MATHEMATICS,
    ),
)

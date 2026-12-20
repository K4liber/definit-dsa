from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.object import OBJECT


class _Variation(Definition):
    plain_mentions = ("temperature",)

    def _get_content(self) -> str:
        return f"""
A difference or change between {OBJECT.key.get_reference(phrase="objects")} of the same kind, or in the same
{OBJECT.key.get_reference()} from one moment to the next. Two things show variation when they are not exactly
alike, and a thing varies when it is not always the same.

---

The daily temperature shows variation: it is 15 degrees on one day and 20 degrees on the next. In contrast, the
{NUMBER.key.get_reference(phrase="number")} of days in a week shows no variation, because it is always 7.
"""


VARIATION = _Variation(
    key=DefinitionKey(
        name="variation",
        field=FieldName.MATHEMATICS,
    ),
)

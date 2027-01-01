from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT


class _Variation(Definition):
    plain_mentions = ("degrees", "temperature",)

    def _get_content(self) -> str:
        return f"""
A difference or change between {OBJECT.key.get_reference(phrase="objects")} of the same kind, or in the same
{OBJECT.key.get_reference()} from one moment to the next. Two things show variation when they are not exactly
alike, and a thing varies when it is not always the same.

---

The daily temperature shows variation: it is 15 degrees on one day and 20 degrees on the next. In contrast, the
number of days in a week shows no variation, because it is always 7.

:::question
Which situation shows variation?
- A) The number of days in a week, because it is always 7
- B) The daily temperature: 15 degrees on one day and 20 degrees on the next
- C) A fixed quantity used as a standard for comparison
- D) Two groups of {OBJECT.key.get_reference(phrase="objects")} that never change
Correct: B
:::
"""


VARIATION = _Variation(
    key=DefinitionKey(
        name="variation",
        field=FieldName.MATHEMATICS,
    ),
)

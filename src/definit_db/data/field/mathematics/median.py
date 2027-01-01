from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.sorting import SORTING


class _Median(Definition):
    forms = ("middle values",)

    def _get_content(self) -> str:
        return f"""
The median of a {SEQUENCE.key.get_reference()} of values
is the middle value when the values are {ORDER.key.get_reference(phrase="ordered")}.

If there is an even number of values, the
median is typically taken to be the average of the two middle values.

---

For the {SEQUENCE.key.get_reference(phrase="sequence")} (3, 1, 2), {SORTING.key.get_reference(phrase="ordering")} the
values gives (1, 2, 3), so the median is 2.

For the {SEQUENCE.key.get_reference(phrase="sequence")} (3, 1, 4, 2), {SORTING.key.get_reference(phrase="ordering")}
the
values gives (1, 2, 3, 4). Since there is an even
number of values, the median is the average of
the two middle values, 2 and 3, which is 2.5.

:::question
In this example, what is the median of the {SEQUENCE.key.get_reference(phrase="sequence")} (3, 1, 4, 2)?
- A) 2
- B) 2.5
- C) 3
- D) 1.5
Correct: B
:::
"""


MEDIAN = _Median(
    key=DefinitionKey(
        name="median",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["middle value"],
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _DecimalExpansion(Definition):
    plain_mentions = ("point",)

    def _get_content(self) -> str:
        return """
A decimal expansion is a way of writing a number using 0 through 9. Each place to the right
of the decimal point is worth 1/10 as much as the place before it. The places after the
decimal point can end or continue forever.

---

The decimal expansion of 3/4 is 0.75: the 7 stands for 7/10 and the 5 stands for 5/100.
The decimal expansion of 1/3 is 0.333..., with the 3 repeating forever.

:::question
In the decimal expansion 0.75, each place right of the decimal point is worth 1/10 as much as the place before it. What does the 5 stand for?
- A) 5/10
- B) 5/100
- C) 5
- D) 5/1000
Correct: B
:::
"""


DECIMAL_EXPANSION = _DecimalExpansion(
    key=DefinitionKey(
        name="decimal expansion",
        field=FieldName.MATHEMATICS,
    ),
)

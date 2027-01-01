from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _AdditiveInverse(Definition):
    forms = ("additive inverses",)

    def _get_content(self) -> str:
        return """
The additive inverse of a number is the number that gives a sum of zero when added to it.

---

The additive inverse of 5 is -5 because `5 + (-5) = 0`. Zero is its own additive inverse.

:::question
Which number is the additive inverse of 7: the number that gives a sum of zero when added to 7?
- A) 7
- B) 0
- C) -7
- D) 1/7
Correct: C
:::
"""


ADDITIVE_INVERSE = _AdditiveInverse(
    key=DefinitionKey(name="additive inverse", field=FieldName.MATHEMATICS),
)

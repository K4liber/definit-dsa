from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.result import RESULT


class _Square(Definition):
    forms = ("squares",)

    def _get_content(self) -> str:
        return f"""
The square of a number is the {RESULT.key.get_reference(phrase="result")} of
multiplying that
number by itself
(written n² = n × n).

---

3² = 3 × 3 = 9

5² = 5 × 5 = 25

7² = 7 × 7 = 49

:::question
What is the square of 5?
- A) 5 + 5 = 10
- B) 25: the {RESULT.key.get_reference(phrase="result")} of multiplying 5 by itself
- C) 1/5
- D) 5 × 2 = 10
Correct: B
:::
"""


SQUARE = _Square(
    key=DefinitionKey(
        name="square",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["squaring"],
)

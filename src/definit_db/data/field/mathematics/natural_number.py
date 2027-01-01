from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.pi import PI


class _NaturalNumber(Definition):
    forms = ("natural numbers",)

    def _get_content(self) -> str:
        return f"""
A natural number is a number used for counting:
0, 1, 2, 3, and so on.

---

Natural numbers: 0, 1, 2, 3, 4, 5, ...

-1 and -5 are not natural numbers — they are negative.
1.5 and {PI.key.get_reference(phrase="π")} are not natural numbers either — a natural number has no fractional part.

:::question
Which of the following is a natural number: a number used for counting, with no fractional part?
- A) -1
- B) 1.5
- C) 3
- D) {PI.key.get_reference(phrase="π")}
Correct: C
:::
"""


NATURAL_NUMBER = _NaturalNumber(
    key=DefinitionKey(
        name="natural number",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["counting number"],
)

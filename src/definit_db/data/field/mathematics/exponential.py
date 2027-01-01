from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.term import TERM


class _Exponential(Definition):
    forms = ("exponentially", "exponentials")

    plain_mentions = (
        "a*",
        "scaling",
    )

    def _get_content(self) -> str:
        return f"""
Growth or scaling where each step multiplies a quantity by the same number. A value is
exponential when it follows a pattern such as 2^n, 3^n, or more generally a*b^n.

---

The {SEQUENCE.key.get_reference(phrase="sequence")} 1, 2, 4, 8, 16 is exponential because each
{TERM.key.get_reference(phrase="term")} is obtained by multiplying the previous one by the
same number: 2.

:::question
A {SEQUENCE.key.get_reference(phrase="sequence")} starts 3, 6, 12, 24, and each {TERM.key.get_reference(phrase="term")} is obtained by multiplying the previous one by the same number. What is the next {TERM.key.get_reference(phrase="term")}?
- A) 30
- B) 36
- C) 48
- D) 96
Correct: C
:::
"""


EXPONENTIAL = _Exponential(
    key=DefinitionKey(
        name="exponential",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("exponential growth",),
)

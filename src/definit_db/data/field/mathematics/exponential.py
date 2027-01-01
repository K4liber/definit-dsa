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
In this example, why is the {SEQUENCE.key.get_reference(phrase="sequence")} 1, 2, 4, 8, 16 exponential?
- A) Because each {TERM.key.get_reference(phrase="term")} is obtained by multiplying the previous one by the same number: 2
- B) Because each {TERM.key.get_reference(phrase="term")} is obtained by adding the same number
- C) Because all its {TERM.key.get_reference(phrase="terms")} are even
- D) Because it has five {TERM.key.get_reference(phrase="terms")}
Correct: A
:::
"""


EXPONENTIAL = _Exponential(
    key=DefinitionKey(
        name="exponential",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("exponential growth",),
)

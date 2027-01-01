from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.constant import CONSTANT
from definit_db.data.field.mathematics.factor import FACTOR
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.term import TERM


class _ConstantFactor(Definition):
    forms = ("constant factors",)

    plain_mentions = ("Doubling",)

    def _get_content(self) -> str:
        return f"""
A {CONSTANT.key.get_reference()} that multiplies another quantity, such as a {TERM.key.get_reference()} or a
{FUNCTION.key.get_reference(phrase="function")}. Because the {FACTOR.key.get_reference()} stays the same,
it changes only the size of the
{RESULT.key.get_reference(phrase="result")}, not how fast the {RESULT.key.get_reference(phrase="result")}
grows when the multiplied quantity grows.

---

In f(n) = 5n² the constant factor is 5: for every n, f(n) is 5 times as large as n². Doubling n makes both n² and
5n² about four times larger, so the constant factor does not change how f(n) grows with n.

:::question
In this example, what is the constant factor in f(n) = 5n²?
- A) n²
- B) 5: the {CONSTANT.key.get_reference(phrase="constant")} that multiplies the {TERM.key.get_reference(phrase="term")} n², changing only the size of the {RESULT.key.get_reference(phrase="result")}, not how fast it grows
- C) 2
- D) f(n)
Correct: B
:::
"""


CONSTANT_FACTOR = _ConstantFactor(
    key=DefinitionKey(
        name="constant factor",
        field=FieldName.MATHEMATICS,
    ),
)

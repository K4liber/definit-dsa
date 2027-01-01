from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.variable import VARIABLE


class _Constant(Definition):
    forms = ("constants",)

    plain_mentions = ("referred",)

    def _get_content(self) -> str:
        return f"""
A quantity that keeps the same value and does not change, in contrast to a
{VARIABLE.key.get_reference(phrase="variable")}, which can take different
values. A constant is often a number, such as 3 or -5, but it can also be a fixed quantity
that is referred to by a name.

---

In the {EXPRESSION.key.get_reference(phrase="expression")} 3x + 5, the values 3 and 5 are constants, while x is a
{VARIABLE.key.get_reference(phrase="variable")}: 3 and 5 keep the same value no
matter what x is. The number of days in a week is also a constant: it is always 7.

:::question
In the {EXPRESSION.key.get_reference(phrase="expression")} 4y + 7, which values are constants?
- A) 4 and 7
- B) 4, y, and 7
- C) y only
- D) None of them
Correct: A
:::
"""


CONSTANT = _Constant(
    key=DefinitionKey(
        name="constant",
        field=FieldName.MATHEMATICS,
    ),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.square import SQUARE
from definit_db.data.field.mathematics.symbol import SYMBOL


class _Variable(Definition):
    forms = ("variables",)

    def _get_content(self) -> str:
        return f"""
A {SYMBOL.key.get_reference()} that stands for a value that is not fixed: the value may be unknown, may be chosen
freely, or may change from one case to the next. A variable is usually written as a letter, such as x, y, or n.

---

In the equation x + 2 = 5, the variable x stands for an unknown value; here it is 3. In the formula A = s², the
variables A and s stand for the area and the side length of any {SQUARE.key.get_reference(phrase="square")}, and they
change from one {SQUARE.key.get_reference(phrase="square")} to the next.

:::question
In this example, what is x in the equation x + 2 = 5?
- A) A {SYMBOL.key.get_reference(phrase="symbol")} that stands for a value that is not fixed: here an unknown value, 3
- B) A quantity that keeps the same value in every equation
- C) The {RESULT.key.get_reference(phrase="result")} 5
- D) The {SQUARE.key.get_reference(phrase="square")} of 2
Correct: A
:::
"""


VARIABLE = _Variable(
    key=DefinitionKey(
        name="variable",
        field=FieldName.MATHEMATICS,
    ),
)

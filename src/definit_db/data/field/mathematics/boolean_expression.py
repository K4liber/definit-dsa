from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.expression import EXPRESSION


class _BooleanExpression(Definition):
    forms = ("boolean expressions",)

    def _get_content(self) -> str:
        return f"""
An {EXPRESSION.key.get_reference()} that evaluates to either true or false.

---

The boolean expression 3 < 5 compares two numbers and evaluates to true.

:::question
Which of the following is a boolean {EXPRESSION.key.get_reference(phrase="expression")}?
- A) 3 < 5, which evaluates to true
- B) 2 + 3, which evaluates to 5
- C) x + 2, which represents a value
- D) The letter "a"
Correct: A
:::
"""


BOOLEAN_EXPRESSION = _BooleanExpression(
    key=DefinitionKey(
        name="boolean expression",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("logical expression",),
)

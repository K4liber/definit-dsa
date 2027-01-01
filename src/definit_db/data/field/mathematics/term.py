from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Term(Definition):
    forms = ("terms",)

    def _get_content(self) -> str:
        return f"""
One of the parts of an {EXPRESSION.key.get_reference()} that are joined by addition or subtraction, or one of the
{ITEM.key.get_reference(phrase="items")} of a {SEQUENCE.key.get_reference()}. The terms of an
{EXPRESSION.key.get_reference(phrase="expression")} are what is
added and subtracted, and the terms of a {SEQUENCE.key.get_reference(phrase="sequence")} are what comes one after
another.

---

In the {EXPRESSION.key.get_reference()} 4x - 2y + 9 the terms are 4x, -2y, and 9. In the
{SEQUENCE.key.get_reference()} 2, 4, 6, 8 the third term is 6.

:::question
In this example, what are the terms in 4x - 2y + 9?
- A) 4, 2, and 9
- B) 4x, -2y, and 9
- C) x and y only
- D) 4x and 2y only
Correct: B
:::
"""


TERM = _Term(
    key=DefinitionKey(
        name="term",
        field=FieldName.MATHEMATICS,
    ),
)

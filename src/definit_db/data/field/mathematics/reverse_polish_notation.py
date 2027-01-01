from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.operand import OPERAND
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _ReversePolishNotation(Definition):
    plain_mentions = ("means",)

    def _get_content(self) -> str:
        return f"""
Reverse Polish notation is a way of writing a {SEQUENCE.key.get_reference()} of
{OPERAND.key.get_reference(phrase="operands")} and {OPERATION.key.get_reference(phrase="operations")} so that each
{OPERATION.key.get_reference(phrase="operation")} appears after the {OPERAND.key.get_reference(phrase="operands")} it
applies to.

---

The {EXPRESSION.key.get_reference(phrase="expression")} "3 4 +" is written in Reverse Polish notation. It means
applying the addition
{OPERATION.key.get_reference(phrase="operation")} to the {OPERAND.key.get_reference(phrase="operands")} 3 and 4,
which gives 7.

:::question
Reverse Polish notation writes a {SEQUENCE.key.get_reference(phrase="sequence")} of {OPERAND.key.get_reference(phrase="operands")} and {OPERATION.key.get_reference(phrase="operations")} so that each {OPERATION.key.get_reference(phrase="operation")} appears after the {OPERAND.key.get_reference(phrase="operands")} it applies to. How is the {EXPRESSION.key.get_reference(phrase="expression")} "3 + 4" written in Reverse Polish notation?
- A) + 3 4
- B) 3 4 +
- C) 3 + 4
- D) (3 + 4)
Correct: B
:::
"""


REVERSE_POLISH_NOTATION = _ReversePolishNotation(
    key=DefinitionKey(
        name="Reverse Polish notation",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["RPN", "postfix notation"],
)

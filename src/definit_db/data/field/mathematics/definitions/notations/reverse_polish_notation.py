from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.expression import EXPRESSION
from definit_db.data.field.mathematics.definitions.fundamental.operand import OPERAND
from definit_db.data.field.mathematics.definitions.fundamental.operation import OPERATION
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _ReversePolishNotation(Definition):
    plain_mentions = (
        "called",
        "means",
    )

    def _get_content(self) -> str:
        return f"""
Reverse Polish notation, also called postfix notation, is a way of writing a {SEQUENCE.key.get_reference()} of
{OPERAND.key.get_reference(phrase="operands")} and {OPERATION.key.get_reference(phrase="operations")} so that each
{OPERATION.key.get_reference(phrase="operation")} appears after the {OPERAND.key.get_reference(phrase="operands")} it
applies to.

---

The {EXPRESSION.key.get_reference(phrase="expression")} "3 4 +" is written in Reverse Polish notation. It means
applying the addition
{OPERATION.key.get_reference(phrase="operation")} to the {OPERAND.key.get_reference(phrase="operands")} 3 and 4,
which gives 7.
"""


REVERSE_POLISH_NOTATION = _ReversePolishNotation(
    key=DefinitionKey(
        name="Reverse Polish notation",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["RPN", "postfix notation"],
)

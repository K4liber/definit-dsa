from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.boolean_expression import BOOLEAN_EXPRESSION
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.logical_operator import LOGICAL_OPERATOR
from definit_db.data.field.mathematics.unary_operation import UNARY_OPERATION


class _NotOperator(Definition):
    forms = ("negations",)

    def _get_content(self) -> str:
        return f"""
A {UNARY_OPERATION.key.get_reference(phrase="unary operation")} and
{LOGICAL_OPERATOR.key.get_reference(phrase="logical operator")} that inverts the truth value of its
{INPUT_DATA.key.get_reference(phrase="input")}.

For a {BOOLEAN_EXPRESSION.key.get_reference(phrase="boolean expression")} A:
- NOT A is true when A is false.
- NOT A is false when A is true.

---

Given the {BOOLEAN_EXPRESSION.key.get_reference("boolean expression")} "it is raining" (true), 
NOT inverts it as "NOT it is raining", which evaluates to false since the original 
{EXPRESSION.key.get_reference(phrase="expression")} was true.

:::question
A {BOOLEAN_EXPRESSION.key.get_reference(phrase="boolean expression")} has truth value false. What is its truth value after applying NOT twice?
- A) It becomes true
- B) It remains false
- C) It becomes undefined
- D) It changes to NOT
Correct: B
:::
"""


NOT_OPERATOR = _NotOperator(
    key=DefinitionKey(
        name="NOT",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["logical NOT", "negation"],
)

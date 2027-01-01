from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.boolean_expression import BOOLEAN_EXPRESSION
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.logical_operator import LOGICAL_OPERATOR


class _OrOperator(Definition):
    def _get_content(self) -> str:
        return f"""
A {LOGICAL_OPERATOR.key.get_reference(phrase="logical operator")} that is true
if at least one of its {INPUT_DATA.key.get_reference(phrase="inputs")} is true.

Equivalently, for two {BOOLEAN_EXPRESSION.key.get_reference(phrase="boolean expressions")} A and B, A OR B is false
only when both A and B are false.

---

Given the {BOOLEAN_EXPRESSION.key.get_reference("boolean expressions")} "it is raining" (true) and "it is windy" 
(false), OR combines them as "it is raining OR it is windy", which evaluates to true 
because at least one of the two {EXPRESSION.key.get_reference(phrase="expressions")} is true.

:::question
A is false and B is false. What is the value of A OR B?
- A) True
- B) False
- C) True only when exactly one is true
- D) Always false
Correct: B
:::
"""


OR_OPERATOR = _OrOperator(
    key=DefinitionKey(
        name="OR",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["logical OR", "disjunction"],
)

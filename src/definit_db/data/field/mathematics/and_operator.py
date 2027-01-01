from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.boolean_expression import BOOLEAN_EXPRESSION
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.logical_operator import LOGICAL_OPERATOR


class _AndOperator(Definition):
    forms = ("AND operation",)

    def _get_content(self) -> str:
        return f"""
A {LOGICAL_OPERATOR.key.get_reference(phrase="logical operator")} that is true
only when all of its {INPUT_DATA.key.get_reference(phrase="inputs")} are true.

For two {BOOLEAN_EXPRESSION.key.get_reference(phrase="boolean expressions")} A and B, A AND B is true exactly when
both A and B are true.

---

Given the {BOOLEAN_EXPRESSION.key.get_reference("boolean expressions")} "it is raining" (true) and "it is windy" 
(true), AND combines them as "it is raining AND it is windy", which evaluates to true 
because both {EXPRESSION.key.get_reference(phrase="expressions")} are true.

:::question
When is A AND B true?
- A) When at least one is true
- B) When both are false
- C) Always
- D) Exactly when both A and B are true
Correct: D
:::
"""


AND_OPERATOR = _AndOperator(
    key=DefinitionKey(
        name="AND",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("logical AND", "conjunction"),
)

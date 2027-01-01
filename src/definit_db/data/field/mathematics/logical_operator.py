from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.boolean import BOOLEAN
from definit_db.data.field.mathematics.boolean_expression import BOOLEAN_EXPRESSION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.result import RESULT


class _LogicalOperator(Definition):
    def _get_content(self) -> str:
        return f"""
An operator that takes one or more
{BOOLEAN_EXPRESSION.key.get_reference(phrase="boolean expressions")} as
{INPUT_DATA.key.get_reference(phrase="input")} and produces a {BOOLEAN.key.get_reference(phrase="boolean")}
{OUTPUT.key.get_reference(phrase="output")}.

---

Combining the {BOOLEAN_EXPRESSION.key.get_reference("boolean expressions")} "true" and "false" with the word 
"and" produces the single {BOOLEAN.key.get_reference(phrase="boolean")} {OUTPUT.key.get_reference(phrase="output")}
"false". The word "and" here acts as a 
logical operator, taking two {BOOLEAN.key.get_reference(phrase="boolean")}
{INPUT_DATA.key.get_reference(phrase="inputs")} and producing one {BOOLEAN.key.get_reference(phrase="boolean")}
{RESULT.key.get_reference(phrase="result")}.

:::question
Which {BOOLEAN_EXPRESSION.key.get_reference(phrase="boolean expression")} produces the {OUTPUT.key.get_reference(phrase="output")} true?
- A) true ∧ false
- B) false ∧ true
- C) true ∧ true
- D) false ∧ false
Correct: C
:::
"""


LOGICAL_OPERATOR = _LogicalOperator(
    key=DefinitionKey(
        name="Logical operator",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["boolean operator"],
)

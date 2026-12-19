from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.boolean_expression import BOOLEAN_EXPRESSION
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT


class _LogicalOperator(Definition):
    def _get_content(self) -> str:
        return f"""
An operator that takes one or more
{BOOLEAN_EXPRESSION.key.get_reference(phrase="boolean expressions")} as
{INPUT_DATA.key.get_reference(phrase="input")} and produces a boolean {OUTPUT.key.get_reference(phrase="output")}.

---

Combining the {BOOLEAN_EXPRESSION.key.get_reference("boolean expressions")} "true" and "false" with the word 
"and" produces the single boolean {OUTPUT.key.get_reference(phrase="output")} "false". The word "and" here acts as a 
logical operator, taking two boolean {INPUT_DATA.key.get_reference(phrase="inputs")} and producing one boolean result.
"""


LOGICAL_OPERATOR = _LogicalOperator(
    key=DefinitionKey(
        name="Logical operator",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["boolean operator"],
)

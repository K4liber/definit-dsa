from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.symbol import SYMBOL


class _Syntax(Definition):
    def _get_content(self) -> str:
        return f"""
Syntax specifies the rules for arranging {SYMBOL.key.get_reference(phrase="symbols")} into valid
{EXPRESSION.key.get_reference(phrase="expressions")} in a language.

---

If a language requires matching parentheses, `2 * (3 + 4)` follows its syntax but `2 * (3 + 4` does not.

:::question
In this example, which text follows the rules for arranging {SYMBOL.key.get_reference(phrase="symbols")} into valid {EXPRESSION.key.get_reference(phrase="expressions")}?
- A) 2 * (3 + 4
- B) 2 * (3 + 4)
- C) (2 * 3 + 4
- D) 2 * )3 + 4(
Correct: B
:::
"""


SYNTAX = _Syntax(
    key=DefinitionKey(name="syntax", field=FieldName.COMPUTER_SCIENCE),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.syntax import SYNTAX
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.symbol import SYMBOL


class _Parsing(Definition):
    forms = ("parse", "parses", "parsed")

    def _get_content(self) -> str:
        return f"""
Parsing identifies how the parts of a text fit together according to the
{SYNTAX.key.get_reference(phrase="syntax")} of a language.

---

When parsing `2 + 3 * 4`, the rules of arithmetic group `3 * 4` together before addition. The
{EXPRESSION.key.get_reference(phrase="expression")} has the same structure as `2 + (3 * 4)`.

:::question
In this example, which word describes identifying how the parts of a text fit together?
- A) Evaluating the {EXPRESSION.key.get_reference(phrase="expression")}
- B) Writing the text
- C) Reversing the {SYMBOL.key.get_reference(phrase="symbols")}
- D) Parsing
Correct: D
:::
"""


PARSING = _Parsing(
    key=DefinitionKey(name="parsing", field=FieldName.COMPUTER_SCIENCE),
)

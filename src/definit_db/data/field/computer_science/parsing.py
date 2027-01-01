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
Which {EXPRESSION.key.get_reference(phrase="expression")} shows the same grouping required by arithmetic precedence for 8 + 2 * 5?
- A) (8 + 2) * 5
- B) 8 + (2 * 5)
- C) (8 + 2 * 5)
- D) 8 * (2 + 5)
Correct: B
:::
"""


PARSING = _Parsing(
    key=DefinitionKey(name="parsing", field=FieldName.COMPUTER_SCIENCE),
)

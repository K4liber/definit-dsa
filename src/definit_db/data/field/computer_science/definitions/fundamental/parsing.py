from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.syntax import SYNTAX
from definit_db.data.field.mathematics.definitions.fundamental.expression import EXPRESSION


class _Parsing(Definition):
    forms = ("parse", "parses", "parsed")

    def _get_content(self) -> str:
        return f"""
Parsing identifies how the parts of a text fit together according to the
{SYNTAX.key.get_reference(phrase="syntax")} of a language.

---

When parsing `2 + 3 * 4`, the rules of arithmetic group `3 * 4` together before addition. The
{EXPRESSION.key.get_reference(phrase="expression")} has the same structure as `2 + (3 * 4)`.
"""


PARSING = _Parsing(
    key=DefinitionKey(name="parsing", field=FieldName.COMPUTER_SCIENCE),
)

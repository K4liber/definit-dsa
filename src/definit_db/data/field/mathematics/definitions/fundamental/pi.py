from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.circumference import CIRCUMFERENCE
from definit_db.data.field.mathematics.definitions.fundamental.decimal_expansion import DECIMAL_EXPANSION
from definit_db.data.field.mathematics.definitions.fundamental.diameter import DIAMETER
from definit_db.data.field.mathematics.definitions.fundamental.unit import UNIT


class _Pi(Definition):
    def _get_content(self) -> str:
        return f"""
The number π is the ratio of a circle's {CIRCUMFERENCE.key.get_reference()} to its
{DIAMETER.key.get_reference()}. Its value is
approximately 3.14159; its {DECIMAL_EXPANSION.key.get_reference(phrase="decimal expansion")}
never terminates and never falls into a repeating pattern.

---

For a circle with a {DIAMETER.key.get_reference()} of 10 {UNIT.key.get_reference(phrase="units")} and a {CIRCUMFERENCE.key.get_reference()}
of approximately 31.4159 {UNIT.key.get_reference(phrase="units")}, the ratio is approximately 31.4159 / 10 = 3.14159.
"""


PI = _Pi(
    key=DefinitionKey(
        name="pi",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["π"],
)

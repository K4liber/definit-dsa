from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.resources import RESOURCES


class _Efficiency(Definition):
    def _get_content(self) -> str:
        return f"""
Efficiency is how well a method uses its {RESOURCES.key.get_reference(phrase="resources")} to achieve a result: an
efficient method reaches the result with little waste of {RESOURCES.key.get_reference(phrase="resources")}, while an
inefficient one needs more of them for the same result.

---

Two ways of finding a name in a phone book reach the same result: reading every page from the first, or opening the
book near the letter the name starts with. The second is more efficient, because it finds the name after reading a
few pages instead of all two hundred.
"""


EFFICIENCY = _Efficiency(
    key=DefinitionKey(
        name="efficiency",
        field=FieldName.MATHEMATICS,
    )
)

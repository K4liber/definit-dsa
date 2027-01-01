from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.resources import RESOURCES
from definit_db.data.field.mathematics.result import RESULT


class _Efficiency(Definition):
    forms = ("efficient", "efficiently", "inefficiencies", "inefficient")

    def _get_content(self) -> str:
        return f"""
Efficiency is how well a method uses its {RESOURCES.key.get_reference(phrase="resources")} to achieve a
{RESULT.key.get_reference(phrase="result")}: an
efficient method reaches the {RESULT.key.get_reference(phrase="result")} with little waste of
{RESOURCES.key.get_reference(phrase="resources")}, while an
inefficient one needs more of them for the same {RESULT.key.get_reference(phrase="result")}.

---

Two ways of finding a name in a phone book reach the same {RESULT.key.get_reference(phrase="result")}: reading every
page from the first, or opening the
book near the letter the name starts with. The second is more efficient, because it finds the name after reading a
few pages instead of all two hundred.

:::question
In this example, why is the second way more efficient?
- A) Because it reaches the {RESULT.key.get_reference(phrase="result")} with little waste of {RESOURCES.key.get_reference(phrase="resources")}: it reads a few pages instead of all two hundred
- B) Because it gives a different {RESULT.key.get_reference(phrase="result")}
- C) Because it needs more {RESOURCES.key.get_reference(phrase="resources")} for the same {RESULT.key.get_reference(phrase="result")}
- D) Because the second way gives no {RESULT.key.get_reference(phrase="result")}
Correct: A
:::
"""


EFFICIENCY = _Efficiency(
    key=DefinitionKey(
        name="efficiency",
        field=FieldName.MATHEMATICS,
    )
)

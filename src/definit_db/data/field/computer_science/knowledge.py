from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.information import INFORMATION


class _Knowledge(Definition):
    def _get_content(self) -> str:
        return f"""
Knowledge is {INFORMATION.key.get_reference()} that a person or system has learned and can use to make
decisions and guide actions. It grows through experience and understanding.

---

A person reads a manual that says `word X opens door A`. After using word X on door A many times,
the person knows to use word X for door A without reading the manual. The {INFORMATION.key.get_reference()} from
the manual, combined with experience, becomes knowledge that guides the action of choosing word X.

:::question
A person reads that `word X opens door A` and then uses word X on door A many times. What does the person gain?
- A) Only {INFORMATION.key.get_reference()} from the manual
- B) Knowledge that combines {INFORMATION.key.get_reference()} with experience to guide actions
- C) Nothing new
- D) Only experience without {INFORMATION.key.get_reference()}
Correct: B
:::
"""


KNOWLEDGE = _Knowledge(
    key=DefinitionKey(
        name="knowledge",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

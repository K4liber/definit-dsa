from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.software_system import SOFTWARE_SYSTEM


class _Application(Definition):
    forms = ("applications", "apps")

    def _get_content(self) -> str:
        return f"""
An application is a {PROGRAM.key.get_reference(phrase="program")} or
{SOFTWARE_SYSTEM.key.get_reference(phrase="software system")} designed to help a user
perform a specific task.

---

A calendar app helps a user find a time for a meeting by showing which times are available.

:::question
A calendar app helps users find available meeting times. Which option best classifies it?
- A) A physical device
- B) A text format
- C) A {DATA_STRUCTURE.key.get_reference(phrase="data structure")}
- D) A {PROGRAM.key.get_reference(phrase="program")} or {SOFTWARE_SYSTEM.key.get_reference(phrase="software system")} designed to help a user perform a specific task, such as a calendar app
Correct: D
:::
"""


APPLICATION = _Application(
    key=DefinitionKey(name="application", field=FieldName.COMPUTER_SCIENCE),
    aliases=("app",),
)

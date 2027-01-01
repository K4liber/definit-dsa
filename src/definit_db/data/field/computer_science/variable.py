from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.label import LABEL


class _Variable(Definition):
    forms = ("variables",)

    plain_mentions = ("event",)

    def _get_content(self) -> str:
        return f"""
A named {COMPUTER_MEMORY.key.get_reference(phrase="memory")} location identified by a {LABEL.key.get_reference()} 
that holds {DATA.key.get_reference()} which can be modified during {PROGRAM.key.get_reference()} execution. 
A variable associates a name with a value that can change over time.

---

For example, a variable named `count` might initially hold the number 0. Each time a relevant
event occurs, the {STORAGE.key.get_reference(phrase="stored")} value is updated — to 1, then 2, and so on. The name `count` stays the same throughout, but 
the {DATA.key.get_reference(phrase="data")} at that location changes over time.

:::question
In this example, what stays the same throughout?
- A) The value
- B) The memory location's contents
- C) Nothing
- D) The name count, while the {DATA.key.get_reference(phrase="data")} at that {COMPUTER_MEMORY.key.get_reference(phrase="memory")} location changes
Correct: D
:::
"""


VARIABLE = _Variable(DefinitionKey(name="variable", field=FieldName.COMPUTER_SCIENCE))

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.computer_science.definitions.fundamental.storage import STORAGE
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.notations.label import LABEL


class _Variable(Definition):
    forms = ("variables",)

    def _get_content(self) -> str:
        return f"""
A named {COMPUTER_MEMORY.key.get_reference(phrase="memory")} location identified by a {LABEL.key.get_reference()} 
that holds {DATA.key.get_reference()} which can be modified during {PROGRAM.key.get_reference()} execution. 
A variable associates a name with a value that can change over time.

---

For example, a variable named `count` might initially hold the {NUMBER.key.get_reference()} 0. Each time a relevant 
event occurs, the {STORAGE.key.get_reference(phrase="stored")} value is updated — to 1, then 2, and so on. The name `count` stays the same throughout, but 
the {DATA.key.get_reference(phrase="data")} at that location changes over time.
"""


VARIABLE = _Variable(DefinitionKey(name="variable", field=FieldName.COMPUTER_SCIENCE))

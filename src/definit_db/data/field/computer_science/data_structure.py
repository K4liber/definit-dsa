from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _DataStructure(Definition):
    forms = ("data structures",)

    def _get_content(self) -> str:
        return f"""
A way of organizing and {STORAGE.key.get_reference(phrase="storing")} {DATA.key.get_reference(phrase="data")} so it can be 
accessed and modified {EFFICIENCY.key.get_reference(phrase="efficiently")}. A data structure contains a value or group 
of values and the {FUNCTION.key.get_reference(phrase="functions")} or 
{OPERATION.key.get_reference(phrase="operations")} that can be applied to the {DATA.key.get_reference(phrase="data")}.

---

A {LIST.key.get_reference(phrase="list")} of exam scores (72, 85, 90), together with
{OPERATION.key.get_reference(phrase="operations")} such as "add a
score" or "find the highest score", forms a data structure: the values are organized in a {SEQUENCE.key.get_reference()}
and paired with the {FUNCTION.key.get_reference(phrase="functions")}
that act on them.

:::question
A {LIST.key.get_reference(phrase="list")} of scores (60, 80, 70) supports the {OPERATION.key.get_reference(phrase="operation")} "find the highest score". What {RESULT.key.get_reference(phrase="result")} does it produce?
- A) 60
- B) 70
- C) 80
- D) 210
Correct: C
:::
"""


DATA_STRUCTURE = _DataStructure(
    key=DefinitionKey(
        name="data_structure",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

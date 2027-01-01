from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.operation import OPERATION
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
In this example, what do the scores and {OPERATION.key.get_reference(phrase="operations")} form?
- A) A physical device
- B) A data structure: values organized in a {SEQUENCE.key.get_reference(phrase="sequence")} and paired with the {FUNCTION.key.get_reference(phrase="functions")} that act on them, {STORAGE.key.get_reference(phrase="stored")} for {EFFICIENCY.key.get_reference(phrase="efficient")} access
- C) A numerical summary
- D) A written contract
Correct: B
:::
"""


DATA_STRUCTURE = _DataStructure(
    key=DefinitionKey(
        name="data_structure",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

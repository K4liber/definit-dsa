from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.adjacent import ADJACENT
from definit_db.data.field.mathematics.operation import OPERATION


class _BitField(Definition):
    plain_mentions = (
        "set",
        "Setting",
    )

    def _get_content(self) -> str:
        return f"""
A {DATA_STRUCTURE.key.get_reference(phrase="data structure")} that consists of one or more
{ADJACENT.key.get_reference(phrase="adjacent")}
{BIT.key.get_reference(phrase="bits")} which have been {MEMORY_ALLOCATION.key.get_reference(phrase="allocated")} for specific purposes, so that any single
{BIT.key.get_reference(phrase="bit")} or group of {BIT.key.get_reference(phrase="bits")} within the structure can be set
or inspected.

---

For example, a 3-bit field can {STORAGE.key.get_reference(phrase="store")} three independent permission flags - read, write, and execute - one per
{BIT.key.get_reference(phrase="bit")}. Setting the read {BIT.key.get_reference(phrase="bit")} to 1 grants read access,
clearing it to 0 revokes read access, and the same idea applies independently to the write and execute
{BIT.key.get_reference(phrase="bits")}. Because each flag occupies its own {BIT.key.get_reference(phrase="bit")}, all
three can be inspected or changed in a single {OPERATION.key.get_reference()} without disturbing the others.

:::question
A 3-{BIT.key.get_reference(phrase="bit")} field uses the first {BIT.key.get_reference(phrase="bit")} for read, the second for write, and the third for execute. If the {BIT.key.get_reference(phrase="bits")} are 1, 0, 1, which access is allowed?
- A) Read and write access
- B) Write and execute access
- C) Read and execute access
- D) Read, write, and execute access
Correct: C
:::
"""


BIT_FIELD = _BitField(
    key=DefinitionKey(
        name="bit_field",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

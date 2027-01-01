from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.object import OBJECT
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.pointer import POINTER
from definit_db.data.field.computer_science.shallow_copy import SHALLOW_COPY


class _DeepCopy(Definition):
    plain_mentions = ("leaves",)

    def _get_content(self) -> str:
        return f"""
An {OPERATION.key.get_reference(phrase="operation")} that creates a new {OBJECT.key.get_reference(phrase="object")} with
the same value as an existing {OBJECT.key.get_reference(phrase="object")}, including independent copies of the nested
{DATA_STRUCTURE.key.get_reference(phrase="data structures")} it {POINTER.key.get_reference(phrase="refers")} to. The copy uses separate
{MEMORY_ALLOCATION.key.get_reference(phrase="memory allocations")}, so changing nested
{DATA.key.get_reference(phrase="data")} through one {OBJECT.key.get_reference(phrase="object")} does not change the
other {OBJECT.key.get_reference(phrase="object")} through shared {POINTER.key.get_reference(phrase="pointers")}.

---

Suppose {OBJECT.key.get_reference(phrase="object")} A holds a {LIST.key.get_reference(phrase="list")} that itself
{POINTER.key.get_reference(phrase="references")} two other {OBJECT.key.get_reference(phrase="objects")}, B and C. A
deep copy of A produces a new
{OBJECT.key.get_reference(phrase="object")} A' that {POINTER.key.get_reference(phrase="references")} brand-new
copies B' and C' rather than the originals.
Modifying a value inside B through A leaves B' untouched, because A' reaches B' through its own
{POINTER.key.get_reference(phrase="pointers")} and shares no memory with A. A
{SHALLOW_COPY.key.get_reference(phrase="shallow copy")} of A, in contrast, would
reuse the same B and C, so edits made through either copy would be visible through the other.

:::question
After a deep copy is made, a nested value in the original changes. Which option predicts the effect on the copy?
- A) It keeps the same nested {OBJECT.key.get_reference(phrase="objects")}
- B) It copies only the top level
- C) It creates independent copies of nested {DATA_STRUCTURE.key.get_reference(phrase="data structures")} with separate {MEMORY_ALLOCATION.key.get_reference(phrase="memory allocations")}, so changing nested {DATA.key.get_reference(phrase="data")} through one {OBJECT.key.get_reference(phrase="object")} does not affect the other
- D) They are identical
Correct: C
:::
"""


DEEP_COPY = _DeepCopy(
    key=DefinitionKey(
        name="deep copy",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

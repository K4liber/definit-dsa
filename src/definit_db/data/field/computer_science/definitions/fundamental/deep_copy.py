from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.list import LIST
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.computer_science.definitions.fundamental.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.definitions.fundamental.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.definitions.fundamental.object import OBJECT
from definit_db.data.field.computer_science.definitions.fundamental.operation import OPERATION
from definit_db.data.field.computer_science.definitions.fundamental.pointer import POINTER
from definit_db.data.field.computer_science.definitions.fundamental.shallow_copy import SHALLOW_COPY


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
"""


DEEP_COPY = _DeepCopy(
    key=DefinitionKey(
        name="deep copy",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

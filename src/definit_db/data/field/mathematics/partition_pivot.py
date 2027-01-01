from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.partitioning import PARTITIONING
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _PartitionPivot(Definition):
    forms = ("pivot", "pivots")

    def _get_content(self) -> str:
        return f"""
A pivot is a value used in {PARTITIONING.key.get_reference(phrase="partitioning")} to group
{ITEM.key.get_reference(phrase="items")} by how they compare with it.

---

With pivot 4, the {SEQUENCE.key.get_reference(phrase="sequence")} `7, 2, 4, 1, 6` can be divided into `2, 1`
below 4, `4` equal to it, and `7, 6` above it.

:::question
A pivot is a value used in {PARTITIONING.key.get_reference(phrase="partitioning")} to group {ITEM.key.get_reference(phrase="items")} by how they compare with it. With pivot 4, how is the {SEQUENCE.key.get_reference(phrase="sequence")} 7, 2, 4, 1, 6 grouped?
- A) 7, 2 below 4; 4, 1, 6 above
- B) 1, 2, 4 below 4; 6, 7 above
- C) 2, 1 below 4; 4 equal to it; 7, 6 above
- D) All values below 4
Correct: C
:::
"""


PARTITION_PIVOT = _PartitionPivot(
    key=DefinitionKey(name="partition pivot", field=FieldName.MATHEMATICS),
)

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
With pivot 3, how is the {SEQUENCE.key.get_reference(phrase="sequence")} `7, 2, 4, 1, 6` grouped?
- A) 2, 1 below 3; 7, 4, 6 above 3
- B) 7, 2 below 3; 4, 1, 6 above 3
- C) 2, 1, 3 below 3; 7, 4, 6 above 3
- D) All values above 3
Correct: A
:::
"""


PARTITION_PIVOT = _PartitionPivot(
    key=DefinitionKey(name="partition pivot", field=FieldName.MATHEMATICS),
)

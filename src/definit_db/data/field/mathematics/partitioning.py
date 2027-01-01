from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.disjoint_sets import DISJOINT_SETS
from definit_db.data.field.mathematics.intersection import INTERSECTION
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.set import SET
from definit_db.data.field.mathematics.subset import SUBSET
from definit_db.data.field.mathematics.union import UNION


class _Partitioning(Definition):
    forms = (
        "distribute",
        "distributes",
        "partition",
        "partitions",
        "distributing",
        "partitioned",
    )

    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
The process of dividing a {SET.key.get_reference()} into a {COLLECTION.key.get_reference()} of
non-empty, pairwise-{DISJOINT_SETS.key.get_reference(phrase="disjoint")} {SUBSET.key.get_reference("subsets")}
whose {UNION.key.get_reference()} is the original
{SET.key.get_reference(phrase="set")}.

Equivalently, a partition is a {SET.key.get_reference(phrase="set")} of {SUBSET.key.get_reference(phrase="subsets")}
whose pairwise {INTERSECTION.key.get_reference()} is empty.

---

The {SET.key.get_reference()} (1, 2, 3, 4, 5, 6) can be partitioned into the
{SUBSET.key.get_reference(phrase="subsets")} (1, 3, 5) and (2, 4, 6): both are non-empty, their
{INTERSECTION.key.get_reference()} is empty, and their {UNION.key.get_reference()} recovers the original
{SET.key.get_reference(phrase="set")}.

(1, 2, 3) and (3, 4, 5, 6) would not be a valid partition of the same {SET.key.get_reference(phrase="set")}, since they
share the {ITEM.key.get_reference(phrase="element")} 3 — their
{INTERSECTION.key.get_reference(phrase="intersection")} is not empty.

:::question
In this example, which division of (1, 2, 3, 4, 5, 6) is a valid partition?
- A) (1, 2, 3) and (3, 4, 5, 6)
- B) (1, 3, 5) and (2, 4, 6)
- C) (1, 2) and (2, 3, 4, 5, 6)
- D) (1, 2, 3, 4, 5, 6) and (1)
Correct: B
:::
"""


PARTITIONING = _Partitioning(
    key=DefinitionKey(
        name="partitioning",
        field=FieldName.MATHEMATICS,
    )
)

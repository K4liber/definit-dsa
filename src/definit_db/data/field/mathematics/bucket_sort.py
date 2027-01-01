from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.linear_time_complexity import LINEAR_TIME_COMPLEXITY
from definit_db.data.field.mathematics.optimal_solution import OPTIMAL_SOLUTION
from definit_db.data.field.mathematics.partitioning import PARTITIONING
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.uniform_distribution import UNIFORM_DISTRIBUTION


class _BucketSort(Definition):
    def _get_content(self) -> str:
        return f"""
BucketSort is a {SORTING.key.get_reference()} {ALGORITHM.key.get_reference()} that
{PARTITIONING.key.get_reference(phrase="distributes")} the {ITEM.key.get_reference(phrase="elements")} of a
{SEQUENCE.key.get_reference("sequence")} into a number of buckets,
{SORTING.key.get_reference(phrase="sorts")} each bucket individually (often using another
{ALGORITHM.key.get_reference()}), and then concatenates the {SORTING.key.get_reference(phrase="sorted")} buckets to
produce the final {SORTING.key.get_reference(phrase="sorted")}
{SEQUENCE.key.get_reference("sequence")}. Bucket sort can be very {EFFICIENCY.key.get_reference(phrase="efficient")}
when {INPUT_DATA.key.get_reference(phrase="input")} is
{UNIFORM_DISTRIBUTION.key.get_reference(phrase="uniformly distributed")}; in some cases it can achieve
{LINEAR_TIME_COMPLEXITY.key.get_reference(phrase="linear time")} and
approach the {OPTIMAL_SOLUTION.key.get_reference("optimal solution")} for specific
{DISTRIBUTION.key.get_reference(phrase="distributions")}.

---

{SORTING.key.get_reference(phrase="Sort")} [0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21, 0.12] using 4 equal-width buckets
over [0, 1):

{PARTITIONING.key.get_reference(phrase="Distribute")} into buckets:

Bucket 0 [0.00, 0.25): 0.17, 0.21, 0.12

Bucket 1 [0.25, 0.50): 0.39, 0.26

Bucket 2 [0.50, 0.75): 0.72

Bucket 3 [0.75, 1.00): 0.78, 0.94


{SORTING.key.get_reference(phrase="Sort")} each bucket individually:

Bucket 0: [0.12, 0.17, 0.21]

Bucket 1: [0.26, 0.39]

Bucket 2: [0.72]

Bucket 3: [0.78, 0.94]


Concatenate:

[0.12, 0.17, 0.21, 0.26, 0.39, 0.72, 0.78, 0.94]

Because the values are spread roughly uniformly across buckets, each bucket contains only a few
{ITEM.key.get_reference(phrase="elements")}, making the individual {SORTING.key.get_reference(phrase="sorts")} cheap.

:::question
How does bucket sort {SORTING.key.get_reference(phrase="sort")} a {SEQUENCE.key.get_reference(phrase="sequence")}?
- A) By swapping pairs of {ITEM.key.get_reference(phrase="elements")}
- B) By finding the minimum repeatedly
- C) By dividing the {SEQUENCE.key.get_reference(phrase="sequence")} in half
- D) By {PARTITIONING.key.get_reference(phrase="distributing")} the {ITEM.key.get_reference(phrase="elements")} into buckets, {SORTING.key.get_reference(phrase="sorting")} each bucket, and concatenating the {SORTING.key.get_reference(phrase="sorted")} buckets
Correct: D
:::
"""


BUCKET_SORT = _BucketSort(
    key=DefinitionKey(
        name="bucket_sort",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("bin sort",),
)

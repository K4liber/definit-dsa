from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.definitions.algorithm.sorting.sorting import SORTING
from definit_db.data.field.mathematics.definitions.fundamental.constant import CONSTANT
from definit_db.data.field.mathematics.definitions.fundamental.digit import DIGIT
from definit_db.data.field.mathematics.definitions.fundamental.integer import INTEGER
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.iteration import ITERATION
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.object import OBJECT
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER
from definit_db.data.field.mathematics.definitions.fundamental.partitioning import PARTITIONING
from definit_db.data.field.mathematics.definitions.fundamental.radix import RADIX
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _RadixSort(Definition):
    plain_mentions = (
        "based",
        "processing",
    )

    def _get_content(self) -> str:
        return f"""
{RADIX.key.get_reference("Radix")} {SORTING.key.get_reference(phrase="Sort")} is a {SORTING.key.get_reference()}
{ALGORITHM.key.get_reference()} that {SORTING.key.get_reference(phrase="sorts")} a
{SEQUENCE.key.get_reference("sequence")} of {INTEGER.key.get_reference("integers")} (or other
{OBJECT.key.get_reference(phrase="objects")} that can be represented as {INTEGER.key.get_reference(phrase="integers")})
by processing individual {DIGIT.key.get_reference(phrase="digits")} one position at a time, from least significant
{DIGIT.key.get_reference(phrase="digit")} (LSD) to most or most to least
(MSD).

Instead of comparing {ITEM.key.get_reference(phrase="elements")} directly, it {PARTITIONING.key.get_reference(phrase="distributes")} them into buckets according to
the current {DIGIT.key.get_reference(phrase="digit")} and then collects them in
{ORDER.key.get_reference(phrase="order")}. When k (the {NUMBER.key.get_reference(phrase="number")} of
{DIGIT.key.get_reference(phrase="digits")}) is treated as a {CONSTANT.key.get_reference(phrase="constant")}
independent of
n (the {NUMBER.key.get_reference(phrase="number")} of {ITEM.key.get_reference(phrase="elements")}), radix sort runs
in O(n·k) = {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} time — otherwise O(n·k)
is no better than comparison-based {SORTING.key.get_reference(phrase="sorts")}.

---

{SORTING.key.get_reference(phrase="Sorting")} [53, 21, 74, 42, 35] by LSD {RADIX.key.get_reference("radix")}
{SORTING.key.get_reference(phrase="sort")}:


{ITERATION.key.get_reference(phrase="Pass")} 1 — {SORTING.key.get_reference(phrase="sort")} by ones
{DIGIT.key.get_reference(phrase="digit")}:  [21, 42, 53, 74, 35]

{ITERATION.key.get_reference(phrase="Pass")} 2 — {SORTING.key.get_reference(phrase="sort")} by tens
{DIGIT.key.get_reference(phrase="digit")}:  [21, 35, 42, 53, 74]  ✓
"""


RADIX_SORT = _RadixSort(
    key=DefinitionKey(
        name="radix sort",
        field=FieldName.MATHEMATICS,
    ),
)

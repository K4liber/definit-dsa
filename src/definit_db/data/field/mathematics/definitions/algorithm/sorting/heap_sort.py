from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.sorting.sorting import SORTING
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE
from definit_db.data.field.mathematics.definitions.tree.heap_tree import HEAP_TREE
from definit_db.data.field.mathematics.definitions.tree.max_heap import MAX_HEAP
from definit_db.data.field.mathematics.definitions.tree.root import ROOT


class _HeapSort(Definition):
    def _get_content(self) -> str:
        return f"""
Heap Sort is a {SORTING.key.get_reference()} {ALGORITHM.key.get_reference()} that builds a
{HEAP_TREE.key.get_reference(phrase="heap tree")} from the {ITEM.key.get_reference(phrase="elements")} of a
{SEQUENCE.key.get_reference("sequence")}, and
then repeatedly extracts the {ROOT.key.get_reference(phrase="root")} (the maximum or minimum) and restores the
{HEAP_TREE.key.get_reference(phrase="heap")} until the entire {SEQUENCE.key.get_reference("sequence")} is
{SORTING.key.get_reference(phrase="sorted")}.

---

{SORTING.key.get_reference(phrase="Sorting")} [4, 1, 3, 2] using a {MAX_HEAP.key.get_reference(phrase="max-heap")}:


Build {HEAP_TREE.key.get_reference(phrase="heap")}:  [4, 2, 3, 1]

Extract 4 → [3, 2, 1] ; {SORTING.key.get_reference(phrase="sorted")}: [4]

Extract 3 → [2, 1] ; {SORTING.key.get_reference(phrase="sorted")}: [3, 4]

Extract 2 → [1] ; {SORTING.key.get_reference(phrase="sorted")}: [2, 3, 4]

Extract 1 → [] ; {SORTING.key.get_reference(phrase="sorted")}: [1, 2, 3, 4]  ✓
"""


HEAP_SORT = _HeapSort(
    key=DefinitionKey(
        name="heap sort",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("heapsort",),
)

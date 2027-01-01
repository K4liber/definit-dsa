from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.abstract_data_type import ABSTRACT_DATA_TYPE
from definit_db.data.field.computer_science.collection import COLLECTION
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.multiplicity import MULTIPLICITY
from definit_db.data.field.mathematics.multiset import MULTISET
from definit_db.data.field.mathematics.set import SET


class _Bag(Definition):
    forms = ("multisets",)

    def _get_content(self) -> str:
        return f"""
A bag is a {COLLECTION.key.get_reference(phrase="collection")} that allows for the
{STORAGE.key.get_reference(phrase="storage")} of multiple {ITEM.key.get_reference(phrase="items")}, where the same
{ITEM.key.get_reference(phrase="item")} can be {STORAGE.key.get_reference(phrase="stored")} multiple times. It realizes the
{MULTISET.key.get_reference(phrase="multiset")} abstraction as an
{ABSTRACT_DATA_TYPE.key.get_reference(phrase="abstract data type")}, but focuses on the
{OPERATION.key.get_reference(phrase="operations")} of adding {ITEM.key.get_reference(phrase="items")} and
{ITERATION.key.get_reference(phrase="iterating")} over them; removing {ITEM.key.get_reference(phrase="items")} is not
supported.

---

For example, a bag collecting exam scores might hold {72, 85, 72, 90}: the score 72 appears twice, and that 
{MULTIPLICITY.key.get_reference(phrase="multiplicity")} is preserved. A
{PROGRAM.key.get_reference(phrase="program")} can add more scores and walk through
every {STORAGE.key.get_reference(phrase="stored")} {ITEM.key.get_reference(phrase="item")}, but it cannot remove a specific one.

:::question
How does a bag differ from a {SET.key.get_reference(phrase="set")}?
- A) A bag {STORAGE.key.get_reference(phrase="stores")} only {DISTINCTNESS.key.get_reference(phrase="distinct")} {ITEM.key.get_reference(phrase="items")}
- B) A bag allows the same {ITEM.key.get_reference(phrase="item")} to be {STORAGE.key.get_reference(phrase="stored")} multiple times, and removing {ITEM.key.get_reference(phrase="item")}s is not supported
- C) A bag supports removal while a {SET.key.get_reference(phrase="set")} does not
- D) They are identical
Correct: B
:::
"""


BAG = _Bag(
    key=DefinitionKey(
        name="bag",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("multiset",),
)

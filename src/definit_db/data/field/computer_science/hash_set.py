from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.array import ARRAY
from definit_db.data.field.computer_science.hash_table import HASH_TABLE
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.map import MAP
from definit_db.data.field.computer_science.set import SET
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.hash import HASH
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.sorting import SORTING


class _HashSet(Definition):
    forms = ("sets",)

    plain_mentions = (
        "based",
        "tests",
    )

    def _get_content(self) -> str:
        return f"""
A hash set is a {SET.key.get_reference(phrase="set")} implementation that uses a
{HASH_TABLE.key.get_reference(phrase="hash table")} to {STORAGE.key.get_reference(phrase="store")} {DISTINCTNESS.key.get_reference(phrase="distinct")}
{ITEM.key.get_reference(phrase="elements")}. It {MAP.key.get_reference(phrase="maps")} each
{ITEM.key.get_reference(phrase="element")} through a {HASH.key.get_reference(phrase="hash")}-based structure so
membership tests, insertions, and removals
can usually be performed {EFFICIENCY.key.get_reference(phrase="efficiently")}.

---

For example, a hash set of registered usernames {{"alice", "bob", "carol"}} {STORAGE.key.get_reference(phrase="stores")} only the names themselves, with no
associated values. To check whether "bob" is already registered, the name is {HASH.key.get_reference(phrase="hashed")} to locate a position in the
underlying {ARRAY.key.get_reference(phrase="array")}, and the {STORAGE.key.get_reference(phrase="stored")} {ITEM.key.get_reference(phrase="element")} at that
position is compared directly. Adding "alice" a second time is detected and ignored, keeping each name present at most
once.

:::question
How does a hash set {STORAGE.key.get_reference(phrase="store")} {DISTINCTNESS.key.get_reference(phrase="distinct")} {ITEM.key.get_reference(phrase="elements")} {EFFICIENCY.key.get_reference(phrase="efficiently")}?
- A) In a {SORTING.key.get_reference(phrase="sorted")} {LIST.key.get_reference(phrase="list")}
- B) Using a {HASH_TABLE.key.get_reference(phrase="hash table")}, {MAP.key.get_reference(phrase="mapping")} each {ITEM.key.get_reference(phrase="element")} through a {HASH.key.get_reference(phrase="hash")}-based structure for {EFFICIENCY.key.get_reference(phrase="efficient")} membership tests
- C) In an {ARRAY.key.get_reference(phrase="array")} without a {HASH.key.get_reference(phrase="hash")}
- D) In a single file
Correct: B
:::
"""


HASH_SET = _HashSet(
    key=DefinitionKey(
        name="hash set",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("hashset", "set"),
)

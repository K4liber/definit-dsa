from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.array import ARRAY
from definit_db.data.field.computer_science.associative_array import ASSOCIATIVE_ARRAY
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.key import KEY
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.hash import HASH
from definit_db.data.field.mathematics.hash_function import HASH_FUNCTION
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.sorting import SORTING


class _HashTable(Definition):
    forms = ("hash tables",)

    plain_mentions = (
        "passed",
    )

    def _get_content(self) -> str:
        return f"""
{DATA_STRUCTURE.key.get_reference(phrase="Data structure")} that implements 
{ASSOCIATIVE_ARRAY.key.get_reference(phrase="associative array")} using a 
{HASH_FUNCTION.key.get_reference(phrase="hash function")} to 
{COMPUTATION.key.get_reference(phrase="compute")} an {INDEX.key.get_reference(phrase="index")} 
into an {ARRAY.key.get_reference(phrase="array")} of buckets or slots, from which the desired value can be found.

---

For example, to {STORAGE.key.get_reference(phrase="store")} a phone book in a hash table, the {KEY.key.get_reference(phrase="key")} "Alice" is passed
through a {HASH_FUNCTION.key.get_reference(phrase="hash function")} that produces an {INDEX.key.get_reference(phrase="index")} such as 42.
The pair ("Alice", "555-0100") is then {STORAGE.key.get_reference(phrase="stored")} at position 42 in the underlying
{ARRAY.key.get_reference(phrase="array")}. To retrieve Alice's number later, the same
{KEY.key.get_reference(phrase="key")} is {HASH.key.get_reference(phrase="hashed")} again to obtain
{INDEX.key.get_reference(phrase="index")} 42, and the value is read directly from that position, making lookup very fast
on average.

:::question
How does a hash table implement an {ASSOCIATIVE_ARRAY.key.get_reference(phrase="associative array")}?
- A) By {SORTING.key.get_reference(phrase="sorting")} all {KEY.key.get_reference(phrase="keys")}
- B) By scanning every entry on each lookup
- C) By using only a single {ARRAY.key.get_reference(phrase="array")}
- D) Using a {HASH_FUNCTION.key.get_reference(phrase="hash function")} to {COMPUTATION.key.get_reference(phrase="compute")} an {INDEX.key.get_reference(phrase="index")} into an {ARRAY.key.get_reference(phrase="array")} of buckets where the value is {STORAGE.key.get_reference(phrase="stored")}
Correct: D
:::
"""


HASH_TABLE = _HashTable(
    key=DefinitionKey(
        name="hash table",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("hash map", "hashmap"),
)

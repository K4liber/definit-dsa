from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.cache import CACHE
from definit_db.data.field.computer_science.hash_table import HASH_TABLE
from definit_db.data.field.computer_science.linked_list import LINKED_LIST
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.randomness import RANDOMNESS


class _LruCache(Definition):
    plain_mentions = ("space",)

    def _get_content(self) -> str:
        return f"""
An LRU cache is a {CACHE.key.get_reference(phrase="cache")} that keeps recently used entries and removes the 
least recently used entry when it needs space for a new one. A common implementation combines a 
{HASH_TABLE.key.get_reference(phrase="hash table")} for fast lookup with a 
{LINKED_LIST.key.get_reference(phrase="linked list")} that records entries from most recently used to least 
recently used. Read and write {OPERATION.key.get_reference(phrase="operations")} update that recency
{ORDER.key.get_reference(phrase="order")}.

---

For example, an LRU cache with capacity 3 receives the accesses A, B, C, A, D in that
{ORDER.key.get_reference(phrase="order")}. After A, B, C the
{CACHE.key.get_reference(phrase="cache")} holds {{A, B, C}} with C most recent. Accessing A again moves it to most
recent, giving {{B, C, A}}. Adding D now needs space, so the least recently used entry B is evicted and the
{CACHE.key.get_reference(phrase="cache")} becomes {{C, A, D}}.

:::question
In this example, which entry does the {CACHE.key.get_reference(phrase="cache")} remove when D is added?
- A) The most recently used entry
- B) A {RANDOMNESS.key.get_reference(phrase="random")} entry
- C) The least recently used entry
- D) The largest entry
Correct: C
:::
"""


LRU_CACHE = _LruCache(
    key=DefinitionKey(
        name="LRU cache",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["least recently used cache"],
)

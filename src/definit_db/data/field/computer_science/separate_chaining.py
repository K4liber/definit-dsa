from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.hash_table import HASH_TABLE
from definit_db.data.field.computer_science.key import KEY
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.mathematics.collection import COLLECTION


class _SeparateChaining(Definition):
    forms = ("chaining",)

    def _get_content(self) -> str:
        return f"""
Separate chaining keeps all entries that go to the same slot of a
{HASH_TABLE.key.get_reference(phrase="hash table")} in a {COLLECTION.key.get_reference(phrase="collection")} at
that slot. A lookup checks the {KEY.key.get_reference(phrase="keys")} there.

---

If the {KEY.key.get_reference(phrase="keys")} `cat` and `dog` both go to slot 3, slot 3 can hold a
{LIST.key.get_reference(phrase="list")} of both entries. Looking up `dog` checks that
{LIST.key.get_reference(phrase="list")}.

:::question
If cat and dog already share slot 3 and bird is added to the same slot, what does the slot hold?
- A) Only bird
- B) Only cat and dog
- C) A {LIST.key.get_reference(phrase="list")} containing cat, dog, and bird
- D) Nothing
Correct: C
:::
"""


SEPARATE_CHAINING = _SeparateChaining(
    key=DefinitionKey(name="separate chaining", field=FieldName.COMPUTER_SCIENCE),
)

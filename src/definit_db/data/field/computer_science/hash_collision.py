from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.hash_table import HASH_TABLE
from definit_db.data.field.computer_science.separate_chaining import SEPARATE_CHAINING
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.hash import HASH
from definit_db.data.field.mathematics.hash_function import HASH_FUNCTION
from definit_db.data.field.mathematics.input_data import INPUT_DATA


class _HashCollision(Definition):
    forms = ("hash collisions",)

    plain_mentions = (
        "key",
        "processed",
        "table",
    )

    def _get_content(self) -> str:
        return f"""
A situation in which two different {INPUT_DATA.key.get_reference(phrase="inputs")} produce the same
{HASH.key.get_reference(phrase="hash value")} when processed by a
{HASH_FUNCTION.key.get_reference(phrase="hash function")}. This can lead to {DATA.key.get_reference(phrase="data")}
integrity issues and is a key consideration in the design of {HASH_FUNCTION.key.get_reference(phrase="hash functions")}
and {HASH_TABLE.key.get_reference(phrase="hash tables")}.

---

Under a {HASH_FUNCTION.key.get_reference(phrase="hash function")} that returns the last
{DIGIT.key.get_reference(phrase="digit")} of a 
number, the {INPUT_DATA.key.get_reference(phrase="inputs")} 17 and 27 both
produce the {HASH.key.get_reference(phrase="hash")} 7, so they collide. When {STORAGE.key.get_reference(phrase="stored")} in a 
{HASH_TABLE.key.get_reference(phrase="hash table")}, both entries land in the same slot, which the table must resolve 
(for example by {SEPARATE_CHAINING.key.get_reference(phrase="separate chaining")}) so that neither value is lost.

:::question
Under the same {HASH_FUNCTION.key.get_reference(phrase="hash function")}, which pair of {INPUT_DATA.key.get_reference(phrase="inputs")} collides, and what value do they produce?
- A) 12 and 22, both producing 2
- B) 13 and 24, both producing 3
- C) 18 and 27, both producing 8
- D) 11 and 22, both producing 1
Correct: A
:::
"""


HASH_COLLISION = _HashCollision(
    key=DefinitionKey(
        name="hash_collision",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

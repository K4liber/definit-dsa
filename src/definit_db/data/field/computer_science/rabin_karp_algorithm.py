from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.hash_collision import HASH_COLLISION
from definit_db.data.field.computer_science.rolling_hash import ROLLING_HASH
from definit_db.data.field.computer_science.string import STRING
from definit_db.data.field.computer_science.substring import SUBSTRING
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.hash import HASH
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.window import WINDOW


class _RabinKarpAlgorithm(Definition):
    def _get_content(self) -> str:
        return f"""
A {STRING.key.get_reference(phrase="string")} searching {ALGORITHM.key.get_reference(phrase="algorithm")} that uses a
{ROLLING_HASH.key.get_reference(phrase="rolling hash")} to find a pattern in a
{STRING.key.get_reference(phrase="string")}. It {COMPUTATION.key.get_reference(phrase="computes")} the {HASH.key.get_reference(phrase="hash")} of the
pattern and the {HASH.key.get_reference(phrase="hash")} of each
{SUBSTRING.key.get_reference(phrase="substring")} of the text of the same length as the pattern, and compares them to
find matches. Because two different {SUBSTRING.key.get_reference(phrase="substrings")} may share the same
{HASH.key.get_reference(phrase="hash")}, the {ALGORITHM.key.get_reference(phrase="algorithm")} checks the
{CHARACTER.key.get_reference(phrase="characters")} directly whenever a {HASH.key.get_reference(phrase="hash")}
match occurs to confirm a real match and avoid false positives from
{HASH_COLLISION.key.get_reference(phrase="hash collisions")}.

---

To search for the pattern `abc` in the text `zabcab`, the {ALGORITHM.key.get_reference(phrase="algorithm")}
{HASH.key.get_reference(phrase="hashes")} `abc`, then {HASH.key.get_reference(phrase="hashes")} each length-3
{SUBSTRING.key.get_reference(phrase="substring")} of the text
(`zab`, `abc`, `bca`, `cab`) using a {ROLLING_HASH.key.get_reference(phrase="rolling hash")} so that each new
{WINDOW.key.get_reference(phrase="window")}'s {HASH.key.get_reference(phrase="hash")} is {COMPUTATION.key.get_reference(phrase="computed")} from the
previous one. Only when a {WINDOW.key.get_reference(phrase="window")}'s {HASH.key.get_reference(phrase="hash")}
equals the pattern's {HASH.key.get_reference(phrase="hash")} does the
{ALGORITHM.key.get_reference(phrase="algorithm")} compare the {CHARACTER.key.get_reference(phrase="characters")} to
confirm the
match.

:::question
Why does the Rabin-Karp algorithm check {CHARACTER.key.get_reference(phrase="characters")} directly whenever a {HASH.key.get_reference(phrase="hash")} match occurs?
- A) Because a {HASH.key.get_reference(phrase="hash")} is slow
- B) Because two different {SUBSTRING.key.get_reference(phrase="substrings")} may share the same {HASH.key.get_reference(phrase="hash value")}
- C) Because the pattern is empty
- D) Because the text is {SORTING.key.get_reference(phrase="sorted")}
Correct: B
:::
"""


RABIN_KARP_ALGORITHM = _RabinKarpAlgorithm(
    key=DefinitionKey(
        name="rabin_karp_algorithm",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["Rabin-Karp", "Karp-Rabin"],
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.square import SQUARE
from definit_db.data.field.mathematics.table import TABLE


class _LookupTable(Definition):
    def _get_content(self) -> str:
        return f"""
A {TABLE.key.get_reference()} whose entries {STORAGE.key.get_reference(phrase="store")} {RESULT.key.get_reference(phrase="results")} in advance so they
can be retrieved directly instead of
being produced by repeating a {COMPUTATION.key.get_reference()}.

---

A lookup table for {SQUARE.key.get_reference(phrase="squares")} can {STORAGE.key.get_reference(phrase="store")} 0 → 0, 1 → 1, 2 → 4, and 3 → 9.
Given 3,
reading its entry returns 9 directly
instead of {COMPUTATION.key.get_reference("calculating")} 3 × 3 again.

:::question
A lookup {TABLE.key.get_reference(phrase="table")} {STORAGE.key.get_reference(phrase="stores")} the {SQUARE.key.get_reference(phrase="square")} of each number from 0 through 3. What happens when it is given 5?
- A) It returns 25 from a {STORAGE.key.get_reference(phrase="stored")} entry
- B) No entry is {STORAGE.key.get_reference(phrase="stored")}, so 25 must be {COMPUTATION.key.get_reference(phrase="computed")}
- C) It returns 9
- D) The {TABLE.key.get_reference(phrase="table")} changes size
Correct: B
:::
"""


LOOKUP_TABLE = _LookupTable(
    key=DefinitionKey(
        name="lookup table",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["LUT"],
)

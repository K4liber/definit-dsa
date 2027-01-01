from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.call import CALL
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.performance import PERFORMANCE
from definit_db.data.field.mathematics.square_root import SQUARE_ROOT
from definit_db.data.field.mathematics.table import TABLE


class _Cache(Definition):
    forms = ("cached",)
    plain_mentions = ("layer", "reduce",)

    def _get_content(self) -> str:
        return f"""
A high-speed {COMPUTER_MEMORY.key.get_reference(phrase="computer memory")} {STORAGE.key.get_reference(phrase="storage")} layer that temporarily
holds frequently accessed or recently used {DATA.key.get_reference()} to reduce access time and improve
{PERFORMANCE.key.get_reference(phrase="performance")}. When {DATA.key.get_reference(phrase="data")} is
requested, the cache is checked first; if the {DATA.key.get_reference(phrase="data")} is found (a cache hit), it can be
retrieved quickly without accessing slower {STORAGE.key.get_reference(phrase="storage")}. If not found (a cache miss),
the {DATA.key.get_reference(phrase="data")} must be fetched from the original source and may be {STORAGE.key.get_reference(phrase="stored")} in the cache for
future use.

---

A common {TABLE.key.get_reference(phrase="table")} of {SQUARE_ROOT.key.get_reference(phrase="square roots")} can be
kept in a cache so that a 
{INFORMATION.key.get_reference()} request for the
{SQUARE_ROOT.key.get_reference(phrase="square root")} of 2 is a hit on every {CALL.key.get_reference(phrase="call")} after
the first. The first lookup {COMPUTATION.key.get_reference(phrase="computes")} the value and {STORAGE.key.get_reference(phrase="stores")} it (a miss); each
later lookup returns the cached value immediately instead of {COMPUTATION.key.get_reference(phrase="recomputing")} it.

:::question
The first request already placed a value in the cache. What happens on the second request for that value?
- A) The {DATA.key.get_reference(phrase="data")} must be fetched from the original source
- B) The cache is cleared
- C) The {DATA.key.get_reference(phrase="data")} is found in the cache and retrieved quickly without accessing slower {STORAGE.key.get_reference(phrase="storage")}
- D) The {PROGRAM.key.get_reference(phrase="program")} stops
Correct: C
:::
"""


CACHE = _Cache(DefinitionKey(name="cache", field=FieldName.COMPUTER_SCIENCE))

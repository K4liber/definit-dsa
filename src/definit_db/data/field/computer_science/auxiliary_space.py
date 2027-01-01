from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.constant import CONSTANT
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT


class _AuxiliarySpace(Definition):
    plain_mentions = ("processes", "space")

    def _get_content(self) -> str:
        return f"""
The extra {COMPUTER_MEMORY.key.get_reference(phrase="memory")} an
{ALGORITHM.key.get_reference(phrase="algorithm")} uses beyond the space needed to 
{STORAGE.key.get_reference(phrase="store")} its 
{INPUT_DATA.key.get_reference(phrase="input")} (or {OUTPUT.key.get_reference(phrase="output")}).

---

An {ALGORITHM.key.get_reference(phrase="algorithm")} that processes its {INPUT_DATA.key.get_reference(phrase="input")}
using only a fixed number of temporary values has
{CONSTANT.key.get_reference(phrase="constant")} auxiliary space, regardless of how large the
{INPUT_DATA.key.get_reference(phrase="input")} grows. In contrast, an {ALGORITHM.key.get_reference(phrase="algorithm")}
that builds a full copy of its {INPUT_DATA.key.get_reference(phrase="input")} into a separate structure uses auxiliary
{COMPUTER_MEMORY.key.get_reference(phrase="memory")} that grows in proportion to the
{INPUT_DATA.key.get_reference(phrase="input")} size.

:::question
An {ALGORITHM.key.get_reference(phrase="algorithm")} builds a full copy of its {INPUT_DATA.key.get_reference(phrase="input")}. What is its auxiliary space?
- A) `O(1)`
- B) `O(log n)`
- C) `O(n)`
- D) `O(n²)`
Correct: C
:::
"""


AUXILIARY_SPACE = _AuxiliarySpace(
    key=DefinitionKey(
        name="auxiliary space",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("extra space",),
)

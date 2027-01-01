from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computational_state import COMPUTATIONAL_STATE
from definit_db.data.field.computer_science.computing import COMPUTING
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.unit import UNIT


class _Bit(Definition):
    forms = ("bits",)

    plain_mentions = ("binary",)

    def _get_content(self) -> str:
        return f"""
The bit is the smallest {UNIT.key.get_reference(phrase="unit")} of {DATA.key.get_reference(phrase="data")} in {COMPUTING.key.get_reference(phrase="computing")}, representing a
binary {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} of either 0 or 1. Bits are the fundamental building
blocks of {DATA.key.get_reference(phrase="data")} and
can convey basic forms of {INFORMATION.key.get_reference(phrase="information")} by representing true/false or on/off
{COMPUTATIONAL_STATE.key.get_reference(phrase="states")}.

---

The {SEQUENCE.key.get_reference(phrase="sequence")} 1011 consists of four bits — 1, 0, 1, and 1 — each representing
a binary {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} that can convey
one basic {UNIT.key.get_reference(phrase="unit")} of {INFORMATION.key.get_reference(phrase="information")}, such as on or off.

:::question
What does a bit represent?
- A) A decimal number
- B) A letter
- C) A binary {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} of either 0 or 1: the smallest {UNIT.key.get_reference(phrase="unit")} of {DATA.key.get_reference(phrase="data")}
- D) A {SEQUENCE.key.get_reference(phrase="sequence")} of {DATA.key.get_reference(phrase="data")}
Correct: C
:::
"""


BIT = _Bit(
    key=DefinitionKey(
        name="bit",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("binary digit",),
)

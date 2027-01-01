from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.control_structure import CONTROL_STRUCTURE
from definit_db.data.field.mathematics.domain import DOMAIN
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Loop(Definition):
    def _get_content(self) -> str:
        return f"""
A {CONTROL_STRUCTURE.key.get_reference(phrase="control structure")} that repeats a {SEQUENCE.key.get_reference()} of
{INSTRUCTION.key.get_reference("instructions")} until a specified {CONDITION.key.get_reference()} is met or for a
predetermined number of {ITERATION.key.get_reference("iterations")}.

---

A loop that repeats the {INSTRUCTION.key.get_reference("instruction")} "add 1 to the total" five times
changes the total from 0 to 5.

:::question
A loop starts with a total of 2 and repeats "add 3 to the total" four times. What is the final total?
- A) 7
- B) 10
- C) 12
- D) 14
Correct: D
:::
"""


LOOP = _Loop(DefinitionKey(name="loop", field=FieldName.MATHEMATICS))

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.code import CODE
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.programming_language import PROGRAMMING_LANGUAGE
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.item import ITEM


class _Pseudocode(Definition):
    plain_mentions = ("set",)

    def _get_content(self) -> str:
        return f"""
An informal, human-readable description of the steps of an 
{ALGORITHM.key.get_reference("algorithm")} or {PROGRAM.key.get_reference("program")}, 
written in a way that resembles {CODE.key.get_reference()} but is not tied to any specific language.
Pseudocode is used to communicate ideas and logic without implementation details.

---

To describe finding the largest value in a {LIST.key.get_reference(phrase="list")}, pseudocode might read: 
"set max to the first {ITEM.key.get_reference(phrase="element")}; for each
remaining {ITEM.key.get_reference(phrase="element")}, if it is greater than max, update max; return max." 
Each line is an {INSTRUCTION.key.get_reference(phrase="instruction")} a programmer could later translate 
into any language without changing the underlying logic.

:::question
Pseudocode says to set max to the first {ITEM.key.get_reference(phrase="element")}, then update max when a larger {ITEM.key.get_reference(phrase="element")} appears. What does it return for the {LIST.key.get_reference(phrase="list")} [2, 7, 3]?
- A) 2
- B) 7
- C) 3
- D) 12
Correct: B
:::
"""


PSEUDOCODE = _Pseudocode(
    key=DefinitionKey(
        name="pseudocode",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["pseudo-code"],
)

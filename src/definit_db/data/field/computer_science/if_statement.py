from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computational_state import COMPUTATIONAL_STATE
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.control_structure import CONTROL_STRUCTURE
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION


class _IfStatement(Definition):
    plain_mentions = (
        "direct",
        "temperature",
    )

    def _get_content(self) -> str:
        return f"""
A {CONTROL_STRUCTURE.key.get_reference(phrase="control structure")} that executes a block of
{INSTRUCTION.key.get_reference("instructions")} only when a given 
{CONDITION.key.get_reference(phrase="condition")} evaluates to true. It is the most direct way to make 
execution depend on the {PROGRAM.key.get_reference(phrase="program")}'s
{COMPUTATIONAL_STATE.key.get_reference(phrase="state")} or
{INPUT_DATA.key.get_reference("input")}.

---

"If the temperature is above 30, turn on the fan" is an if-statement: the
{CONDITION.key.get_reference(phrase="condition")} "temperature above 30" is checked, and the
{INSTRUCTION.key.get_reference(phrase="instruction")} "turn on the fan" runs only when that
{CONDITION.key.get_reference(phrase="condition")} holds. When the
{CONDITION.key.get_reference(phrase="condition")} is false, the
{INSTRUCTION.key.get_reference(phrase="instruction")} is skipped and execution continues with whatever follows.

:::question
When does an if-statement execute its block of {INSTRUCTION.key.get_reference(phrase="instructions")}?
- A) Always
- B) Never
- C) Only when the {CONDITION.key.get_reference(phrase="condition")} is false
- D) Only when a given {CONDITION.key.get_reference(phrase="condition")} evaluates to true
Correct: D
:::
"""


IF_STATEMENT = _IfStatement(
    key=DefinitionKey(
        name="if-statement",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("if statement", "conditional statement"),
)

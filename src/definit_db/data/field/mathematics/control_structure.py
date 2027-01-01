from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _ControlStructure(Definition):
    def _get_content(self) -> str:
        return f"""
A construct that determines the {ORDER.key.get_reference(phrase="order")} in which a {SEQUENCE.key.get_reference()} of 
{INSTRUCTION.key.get_reference("instructions")} is executed, rather than running them once from start to finish.

---

A rule that says "repeat the next {INSTRUCTION.key.get_reference("instruction")} while the door is open"
is a control structure: it decides when and how often the {INSTRUCTION.key.get_reference(phrase="instruction")} runs.

:::question
A rule repeats an {INSTRUCTION.key.get_reference(phrase="instruction")} while a door is open and decides how often it runs. Which option best classifies the rule?
- A) A single {INSTRUCTION.key.get_reference(phrase="instruction")}
- B) A construct that determines the {ORDER.key.get_reference(phrase="order")} in which a {SEQUENCE.key.get_reference(phrase="sequence")} of {INSTRUCTION.key.get_reference(phrase="instructions")} is executed
- C) A single {SEQUENCE.key.get_reference(phrase="sequence")}
- D) A finished {SEQUENCE.key.get_reference(phrase="sequence")} of {INSTRUCTION.key.get_reference(phrase="instructions")}
Correct: B
:::
"""


CONTROL_STRUCTURE = _ControlStructure(
    key=DefinitionKey(
        name="control structure",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("control flow statement",),
)

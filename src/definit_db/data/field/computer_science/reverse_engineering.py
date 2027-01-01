from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.code import CODE
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.software_system import SOFTWARE_SYSTEM
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.square import SQUARE


class _ReverseEngineering(Definition):
    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
The process of analyzing a {PROGRAM.key.get_reference("program")} or 
{SOFTWARE_SYSTEM.key.get_reference(phrase="system")} to 
discover its components, structure, and {OPERATION.key.get_reference("operation")}, often by examining its 
{DATA.key.get_reference("data")} and behavior, without access to its source {CODE.key.get_reference()}. 
Reverse engineering is used to understand how something works.

---

Given a {PROGRAM.key.get_reference(phrase="program")} whose {CODE.key.get_reference(phrase="source code")} is
unavailable, an engineer studies what it does for many different {INPUT_DATA.key.get_reference(phrase="inputs")}:
"{INPUT_DATA.key.get_reference(phrase="input")} 5 gives 25, {INPUT_DATA.key.get_reference(phrase="input")} 6 gives 36,
{INPUT_DATA.key.get_reference(phrase="input")} 7 gives 49." From these observations the engineer infers that the
underlying {ALGORITHM.key.get_reference()} {SQUARE.key.get_reference(phrase="squares")} the
{INPUT_DATA.key.get_reference(phrase="input")} — reconstructing
the logic from behavior alone, without ever reading the original {CODE.key.get_reference(phrase="code")}.

:::question
An engineer studies {INPUT_DATA.key.get_reference(phrase="inputs")} `5 -> 25` and `6 -> 36` and infers {SQUARE.key.get_reference(phrase="squaring")} without {CODE.key.get_reference(phrase="source code")}. Which option best classifies this work?
- A) Writing new {CODE.key.get_reference(phrase="code")}
- B) Analyzing a {PROGRAM.key.get_reference(phrase="program")} or system to discover its components, structure, and {OPERATION.key.get_reference(phrase="operation")}, often without access to its source {CODE.key.get_reference(phrase="code")}
- C) Deleting {PROGRAM.key.get_reference(phrase="programs")}
- D) Translating {CODE.key.get_reference(phrase="code")} into low-level {INSTRUCTION.key.get_reference(phrase="instructions")}
Correct: B
:::
"""


REVERSE_ENGINEERING = _ReverseEngineering(
    key=DefinitionKey(
        name="reverse engineering",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["back engineering"],
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data_type import DATA_TYPE
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.software_system import SOFTWARE_SYSTEM
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.result import RESULT


class _Bug(Definition):
    forms = ("bugs",)

    plain_mentions = ("meant",)

    def _get_content(self) -> str:
        return f"""
An error or defect in a {SOFTWARE_SYSTEM.key.get_reference("software system")}, 
{PROGRAM.key.get_reference("program")}, or {ALGORITHM.key.get_reference("algorithm")} that causes it to 
behave incorrectly or produce unexpected {RESULT.key.get_reference(phrase="results")}.

---

A {PROGRAM.key.get_reference(phrase="program")} meant to {COMPUTATION.key.get_reference(phrase="compute")} the average of exam scores contains the
{INSTRUCTION.key.get_reference(phrase="instruction")} "divide by the count minus one" instead of "divide by the count".
This bug makes every reported average too large, so the {PROGRAM.key.get_reference(phrase="program")} silently produces
incorrect {RESULT.key.get_reference(phrase="results")} rather than failing visibly.

:::question
In this example, what is the division by the count minus one?
- A) A feature
- B) A bug: a defect that makes the {PROGRAM.key.get_reference(phrase="program")} produce incorrect {RESULT.key.get_reference(phrase="results")}
- C) A user preference
- D) A {DATA_TYPE.key.get_reference(phrase="data type")}
Correct: B
:::
"""


BUG = _Bug(
    key=DefinitionKey(
        name="bug",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("software defect",),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.if_statement import IF_STATEMENT
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Branch(Definition):
    forms = (
        "branches",
        "branching",
    )

    def _get_content(self) -> str:
        return f"""
A branch is one possible {PATH.key.get_reference("path")} of execution in a
{PROGRAM.key.get_reference("program")}, typically chosen by evaluating a 
{CONDITION.key.get_reference(phrase="condition")}.

---

An {IF_STATEMENT.key.get_reference(phrase="if-statement")} creates two branches: one taken when the
{CONDITION.key.get_reference(phrase="condition")} is true,
the other when it is false. Each
branch holds its own {SEQUENCE.key.get_reference("sequence")} of 
{INSTRUCTION.key.get_reference("instructions")}, and exactly one of the two
{SEQUENCE.key.get_reference("sequences")} runs on any given execution — the choice between them is what makes 
the {PROGRAM.key.get_reference(phrase="program")}'s behavior depend on its {INPUT_DATA.key.get_reference("input")}.

:::question
An {IF_STATEMENT.key.get_reference(phrase="if-statement")} has a {CONDITION.key.get_reference(phrase="condition")} that is true, false, true across three runs. How many times does each branch run?
- A) The true branch once and the false branch twice
- B) The true branch twice and the false branch once
- C) The true branch three times and the false branch never
- D) Both branches three times
Correct: B
:::
"""


BRANCH = _Branch(
    key=DefinitionKey(
        name="branch",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

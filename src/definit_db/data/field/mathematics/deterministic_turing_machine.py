from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computational_state import COMPUTATIONAL_STATE
from definit_db.data.field.computer_science.state_transition import STATE_TRANSITION
from definit_db.data.field.mathematics.determinism import DETERMINISM
from definit_db.data.field.mathematics.infinity import INFINITY
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.symbol import SYMBOL
from definit_db.data.field.mathematics.table import TABLE
from definit_db.data.field.mathematics.turing_machine import TURING_MACHINE
from definit_db.data.field.mathematics.uniqueness import UNIQUENESS


class _DeterministicTuringMachine(Definition):
    plain_mentions = ("machine",)

    def _get_content(self) -> str:
        return f"""
A {DETERMINISM.key.get_reference("deterministic")} {TURING_MACHINE.key.get_reference("Turing machine")} where each
{INSTRUCTION.key.get_reference()} {UNIQUENESS.key.get_reference("uniquely")} determines the next
{COMPUTATIONAL_STATE.key.get_reference(phrase="state")} and action.
Given the current {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} and the
{SYMBOL.key.get_reference(phrase="symbol")} being read, there is exactly one
possible {STATE_TRANSITION.key.get_reference(phrase="transition")}, making the machine's
behavior completely predictable and reproducible.

---

A {TURING_MACHINE.key.get_reference("Turing machine")} that always writes "1" and moves right when it reads "0", and
always halts when it reads "1", is {DETERMINISM.key.get_reference(phrase="deterministic")}: for every
({COMPUTATIONAL_STATE.key.get_reference(phrase="state")},
{SYMBOL.key.get_reference(phrase="symbol")})
pair there is exactly one {INSTRUCTION.key.get_reference()} to follow, so it behaves the same way every time it runs on
the same {INPUT_DATA.key.get_reference(phrase="input")}.

:::question
What makes a {TURING_MACHINE.key.get_reference(phrase="Turing machine")} {DETERMINISM.key.get_reference(phrase="deterministic")}?
- A) It has no {INSTRUCTION.key.get_reference(phrase="instructions")}
- B) It behaves randomly
- C) Each {INSTRUCTION.key.get_reference(phrase="instruction")} {UNIQUENESS.key.get_reference(phrase="uniquely")} determines the next {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} and action: given the current {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} and {SYMBOL.key.get_reference(phrase="symbol")}, there is exactly one possible {STATE_TRANSITION.key.get_reference(phrase="transition")}
- D) It has an {INFINITY.key.get_reference(phrase="infinite")} {TABLE.key.get_reference(phrase="table")}
Correct: C
:::
"""


DETERMINISTIC_TURING_MACHINE = _DeterministicTuringMachine(
    DefinitionKey(name="deterministic Turing machine", field=FieldName.MATHEMATICS),
    aliases=("DTM",),
)

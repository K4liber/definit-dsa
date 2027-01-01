from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computational_state import COMPUTATIONAL_STATE
from definit_db.data.field.computer_science.state_transition import STATE_TRANSITION
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.infinity import INFINITY
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.symbol import SYMBOL
from definit_db.data.field.mathematics.table import TABLE


class _TuringMachine(Definition):
    plain_mentions = (
        "based",
        "finite",
        "machine",
        "model",
        "processes",
    )

    def _get_content(self) -> str:
        return f"""
A mathematical model of {COMPUTATION.key.get_reference()} that defines an
abstract machine. It consists of an {INFINITY.key.get_reference(phrase="infinite")} tape divided into cells, a head that can read and write
{SYMBOL.key.get_reference(phrase="symbols")} on
the tape, a {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} register that
{STORAGE.key.get_reference(phrase="stores")} the machine's current
{COMPUTATIONAL_STATE.key.get_reference(phrase="state")}, and a finite
{TABLE.key.get_reference(phrase="table")} of
{INSTRUCTION.key.get_reference("instructions")} that determines the machine's behavior. The Turing machine
processes {INPUT_DATA.key.get_reference(phrase="input")} by following a {SEQUENCE.key.get_reference()} of
{STATE_TRANSITION.key.get_reference(phrase="state transitions")} based on the current
{COMPUTATIONAL_STATE.key.get_reference(phrase="state")}
and the {SYMBOL.key.get_reference(phrase="symbol")} being read.

---

Imagine a Turing machine whose tape holds the single {SYMBOL.key.get_reference(phrase="symbol")} "0". Its only
{INSTRUCTION.key.get_reference("instruction")} says: if the head reads "0", write "1" and then stop.
Running the machine performs a {SEQUENCE.key.get_reference()} of one step that reads the
{SYMBOL.key.get_reference(phrase="symbol")}, follows the
{INSTRUCTION.key.get_reference(phrase="instruction")}, and changes the tape from "0" to "1".

:::question
What does a Turing machine, a mathematical model of {COMPUTATION.key.get_reference(phrase="computation")}, consist of?
- A) A single {INSTRUCTION.key.get_reference(phrase="instruction")} only
- B) An {INFINITY.key.get_reference(phrase="infinite")} tape divided into cells, a head that reads and writes {SYMBOL.key.get_reference(phrase="symbols")}, a {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} register, and a finite {TABLE.key.get_reference(phrase="table")} of {INSTRUCTION.key.get_reference(phrase="instructions")}
- C) A finite tape and no head
- D) A {RANDOMNESS.key.get_reference(phrase="random")} number only
Correct: B
:::
"""


TURING_MACHINE = _TuringMachine(
    key=DefinitionKey(
        name="Turing machine",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["TM"],
)

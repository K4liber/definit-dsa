from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.branch import BRANCH
from definit_db.data.field.computer_science.computational_state import COMPUTATIONAL_STATE
from definit_db.data.field.computer_science.state_transition import STATE_TRANSITION
from definit_db.data.field.mathematics.complexity import COMPLEXITY
from definit_db.data.field.mathematics.complexity_theory import COMPLEXITY_THEORY
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.determinism import DETERMINISM
from definit_db.data.field.mathematics.deterministic_turing_machine import DETERMINISTIC_TURING_MACHINE
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.symbol import SYMBOL
from definit_db.data.field.mathematics.turing_machine import TURING_MACHINE


class _NondeterministicTuringMachine(Definition):
    plain_mentions = (
        "machine",
        "model",
    )

    def _get_content(self) -> str:
        return f"""
A {TURING_MACHINE.key.get_reference("Turing machine")} where each {INSTRUCTION.key.get_reference()} can have multiple
possible next {COMPUTATIONAL_STATE.key.get_reference(phrase="states")} and actions. Given the current
{COMPUTATIONAL_STATE.key.get_reference(phrase="state")} and the {SYMBOL.key.get_reference(phrase="symbol")} being
read, the machine can "choose" among
several possible {STATE_TRANSITION.key.get_reference(phrase="transitions")}, effectively exploring multiple
{COMPUTATION.key.get_reference("computational")}
{PATH.key.get_reference("paths")} simultaneously and accepting if any {PATH.key.get_reference(phrase="path")} leads to
acceptance. It recognizes exactly the same languages as a {DETERMINISTIC_TURING_MACHINE.key.get_reference(phrase="deterministic Turing machine")}, but this {BRANCH.key.get_reference(phrase="branching")} can reach an accepting
{PATH.key.get_reference(phrase="path")} in far fewer steps, which makes it a convenient model for reasoning about how
hard a {PROBLEM.key.get_reference("problem")} is to {SOLUTION.key.get_reference(phrase="solve")}.

No physical device implements a nondeterministic Turing machine, and none ever will. The model assumes a device that can
always guess the correct {PATH.key.get_reference("path")} and explore every possible future at once, which no real
device can do. It is a purely mathematical abstraction, useful for defining
{COMPLEXITY_THEORY.key.get_reference(phrase="complexity classes")} and reasoning about
{PROBLEM.key.get_reference(phrase="problem")} {COMPLEXITY.key.get_reference(phrase="hardness")}, not a blueprint for a
buildable device.

---

A {TURING_MACHINE.key.get_reference("Turing machine")} that, upon reading "0", may either write "1" and move
right or instead halt — two different {STATE_TRANSITION.key.get_reference(phrase="transitions")} allowed for the
same ({COMPUTATIONAL_STATE.key.get_reference(phrase="state")},
{SYMBOL.key.get_reference(phrase="symbol")}) pair — is
{DETERMINISM.key.get_reference(phrase="nondeterministic")}. Conceptually it follows both {INSTRUCTION.key.get_reference("instructions")} at once and
accepts the {INPUT_DATA.key.get_reference(phrase="input")} if any of the explored
{PATH.key.get_reference(phrase="paths")} accepts.

:::question
From the same {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} and {SYMBOL.key.get_reference(phrase="symbol")} `1`, a machine may write `0` and move left or move right without writing. Which option best classifies it?
- A) It has no {INSTRUCTION.key.get_reference(phrase="instructions")}
- B) It recognizes fewer languages
- C) Each {INSTRUCTION.key.get_reference(phrase="instruction")} can have multiple possible next {COMPUTATIONAL_STATE.key.get_reference(phrase="states")} and actions, effectively exploring multiple {COMPUTATION.key.get_reference(phrase="computational")} {PATH.key.get_reference(phrase="paths")} simultaneously
- D) It has no tape
Correct: C
:::
"""


NONDETERMINISTIC_TURING_MACHINE = _NondeterministicTuringMachine(
    DefinitionKey(name="nondeterministic Turing machine", field=FieldName.MATHEMATICS),
    aliases=["NDTM", "NTM"],
)

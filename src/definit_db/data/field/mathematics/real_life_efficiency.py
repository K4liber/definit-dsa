from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.in_place_algorithm import IN_PLACE_ALGORITHM
from definit_db.data.field.computer_science.memory_buffer import MEMORY_BUFFER
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.asymptotic_runtime import ASYMPTOTIC_RUNTIME
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.complexity import COMPLEXITY
from definit_db.data.field.mathematics.constant_factor import CONSTANT_FACTOR
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.real_world_performance import REAL_WORLD_PERFORMANCE


class _RealLifeEfficiency(Definition):
    plain_mentions = (
        "factors",
        "processes",
    )

    def _get_content(self) -> str:
        return f"""
real-life efficiency is {EFFICIENCY.key.get_reference("efficiency")} as observed in practice.

It is closely related to {REAL_WORLD_PERFORMANCE.key.get_reference("real-world performance")}, 
and depends on factors such as the {ALGORITHM.key.get_reference("implementation")},
{CONSTANT_FACTOR.key.get_reference(phrase="constant factors")}, and typical 
{INPUT_DATA.key.get_reference("inputs")}.

---

Two {ALGORITHM.key.get_reference("implementations")} of the same {ALGORITHM.key.get_reference()} both run in
{BIG_O_NOTATION.key.get_reference("O(n)")}, but their
real-life {EFFICIENCY.key.get_reference("efficiency")} differs significantly:

{ALGORITHM.key.get_reference(phrase="Implementation")} A: processes each
{ITEM.key.get_reference("element")} {IN_PLACE_ALGORITHM.key.get_reference(phrase="in-place")}, using 2
{OPERATION.key.get_reference("operations")} per
{ITEM.key.get_reference(phrase="element")}.

  {ALGORITHM.key.get_reference(phrase="Implementation")} B: same logic, but copies the entire {INPUT_DATA.key.get_reference("input")}
into a new {MEMORY_BUFFER.key.get_reference(phrase="buffer")} first, adding n extra
{OPERATION.key.get_reference("operations")} of
{EFFICIENCY.key.get_reference("overhead")}.


For n = 1 000 000:

A: ~2 000 000 {OPERATION.key.get_reference("operations")} -> fast in practice

B: ~2 000 000 {OPERATION.key.get_reference("operations")} + 1 000 000 copy -> 50% slower in practice


Both are {BIG_O_NOTATION.key.get_reference("O(n)")} — identical theoretical
{COMPLEXITY.key.get_reference(phrase="complexity")} — but
{ALGORITHM.key.get_reference(phrase="implementation")} B has worse real-life {EFFICIENCY.key.get_reference()} due to a
{CONSTANT_FACTOR.key.get_reference(phrase="constant-factor")} {EFFICIENCY.key.get_reference("overhead")} that theory
ignores.

:::question
Two implementations have the same `O(n)` {COMPLEXITY.key.get_reference(phrase="complexity")}, but one copies the {INPUT_DATA.key.get_reference(phrase="input")} first and performs n extra steps. Which option explains their practical difference?
- A) {BIG_O_NOTATION.key.get_reference(phrase="Big-O notation")} is wrong
- B) Real-life efficiency also depends on implementation, {CONSTANT_FACTOR.key.get_reference(phrase="constant factors")}, and typical {INPUT_DATA.key.get_reference(phrase="inputs")}
- C) One must be incorrect
- D) {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} guarantees equal {ASYMPTOTIC_RUNTIME.key.get_reference(phrase="runtime")}
Correct: B
:::
"""


REAL_LIFE_EFFICIENCY = _RealLifeEfficiency(
    key=DefinitionKey(
        name="real-life efficiency",
        field=FieldName.MATHEMATICS,
    )
)

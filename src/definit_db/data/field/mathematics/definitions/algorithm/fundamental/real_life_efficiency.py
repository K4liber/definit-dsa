from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.algorithms.in_place_algorithm import IN_PLACE_ALGORITHM
from definit_db.data.field.computer_science.definitions.fundamental.memory_buffer import MEMORY_BUFFER
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.complexity import COMPLEXITY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.constant_factor import CONSTANT_FACTOR
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.real_world_performance import (
    REAL_WORLD_PERFORMANCE,
)
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.operation import OPERATION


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
"""


REAL_LIFE_EFFICIENCY = _RealLifeEfficiency(
    key=DefinitionKey(
        name="real-life efficiency",
        field=FieldName.MATHEMATICS,
    )
)

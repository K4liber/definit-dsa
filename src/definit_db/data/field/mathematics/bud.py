from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.bottleneck import BOTTLENECK
from definit_db.data.field.mathematics.brute_force import BRUTE_FORCE
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.loop import LOOP
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.optimization import OPTIMIZATION
from definit_db.data.field.mathematics.overlapping_subproblems import OVERLAPPING_SUBPROBLEMS
from definit_db.data.field.mathematics.performance import PERFORMANCE
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _Bud(Definition):
    plain_mentions = (
        "limit",
        "types",
    )

    def _get_content(self) -> str:
        return f"""
BUD is an {OPTIMIZATION.key.get_reference()} framework for improving 
{ALGORITHM.key.get_reference("algorithms")} by identifying and addressing three types of 
{EFFICIENCY.key.get_reference("inefficiencies")}: {BOTTLENECK.key.get_reference(phrase="Bottlenecks")} 
(the slowest parts that limit overall {PERFORMANCE.key.get_reference(phrase="performance")}), Unnecessary work 
({OPERATION.key.get_reference("operations")} that can be eliminated without affecting the
{RESULT.key.get_reference(phrase="result")}), and Duplicated 
work (redundant {COMPUTATION.key.get_reference("computations")} that can be avoided by reusing previously {COMPUTATION.key.get_reference(phrase="computed")} 
{RESULT.key.get_reference(phrase="results")}). By systematically examining these three areas, BUD helps identify
opportunities for 
{PERFORMANCE.key.get_reference(phrase="performance")} improvement.

---

A {BRUTE_FORCE.key.get_reference("brute-force")} routine that searches for a duplicate value in a 
{SEQUENCE.key.get_reference()} by comparing 
every {ITEM.key.get_reference()} with every other {ITEM.key.get_reference()} can be improved by applying BUD: the nested 
comparison {LOOP.key.get_reference()} is the {BOTTLENECK.key.get_reference(phrase="bottleneck")}, re-checking pairs
that were already ruled out is 
unnecessary work, and re-scanning 
the {SEQUENCE.key.get_reference()} from the start for each {ITEM.key.get_reference()} revisits the same 
{OVERLAPPING_SUBPROBLEMS.key.get_reference("overlapping subproblem")}, which is duplicated work. 
Replacing the nested 
{LOOP.key.get_reference()} with a single {ITERATION.key.get_reference(phrase="pass")} that remembers previously seen 
{ITEM.key.get_reference("elements")} removes all three {EFFICIENCY.key.get_reference("inefficiencies")} 
and lowers the {TIME_COMPLEXITY.key.get_reference(phrase="time complexity")} of the routine.

:::question
A routine applies {SORTING.key.get_reference(phrase="sorting")} in `O(n log n)` before a scan, and the {SORTING.key.get_reference(phrase="sorting")} step dominates. Which BUD category applies?
- A) {BOTTLENECK.key.get_reference(phrase="Bottlenecks")}, because {SORTING.key.get_reference(phrase="sorting")} dominates the routine
- B) Unnecessary work, because {SORTING.key.get_reference(phrase="sorting")} dominates the routine
- C) Duplicated work, because {SORTING.key.get_reference(phrase="sorting")} dominates the routine
- D) Build, because {SORTING.key.get_reference(phrase="sorting")} dominates the routine
Correct: A
:::
"""


BUD = _Bud(
    DefinitionKey(name="BUD", field=FieldName.MATHEMATICS),
    aliases=("bottlenecks, unnecessary work, duplicated work",),
)

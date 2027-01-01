from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.concurrency import CONCURRENCY
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.processor import PROCESSOR
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.performance import PERFORMANCE
from definit_db.data.field.mathematics.quadrant import QUADRANT


class _Parallelism(Definition):
    forms = ("parallel",)

    plain_mentions = (
        "processing",
        "stream",
        "units",
    )

    def _get_content(self) -> str:
        return f"""
A form of {CONCURRENCY.key.get_reference()} where multiple {OPERATION.key.get_reference("operations")} or tasks are
executed simultaneously at the exact same time, typically by utilizing multiple
{PROCESSOR.key.get_reference("processors")} or processing units. Unlike {CONCURRENCY.key.get_reference()}, which is
about managing multiple tasks that may overlap in time, parallelism specifically requires the physical simultaneous
execution of tasks. This approach enables {PROGRAM.key.get_reference("programs")} to achieve significant
{PERFORMANCE.key.get_reference(phrase="performance")} improvements by dividing work across
multiple processing units.

---

Rendering a 4K video frame can be split into four {QUADRANT.key.get_reference(phrase="quadrants")}, each assigned to a
separate {PROCESSOR.key.get_reference(phrase="processor")} that applies the same stream of
{INSTRUCTION.key.get_reference("instructions")} to its {QUADRANT.key.get_reference(phrase="quadrant")} at the exact same
instant. All four finish together, so the frame renders roughly four times faster than on a single
{PROCESSOR.key.get_reference(phrase="processor")} — true parallel execution, not just overlapping progress.

:::question
Four {PROCESSOR.key.get_reference(phrase="processors")} work on four image regions at the exact same instant. Which option best classifies this?
- A) They are identical
- B) Parallelism is slower
- C) Parallelism requires physical simultaneous execution of tasks, typically on multiple {PROCESSOR.key.get_reference(phrase="processors")}, while {CONCURRENCY.key.get_reference(phrase="concurrency")} is about managing overlapping tasks
- D) {CONCURRENCY.key.get_reference(phrase="Concurrency")} requires multiple {PROCESSOR.key.get_reference(phrase="processors")}
Correct: C
:::
"""


PARALLELISM = _Parallelism(
    DefinitionKey(name="parallelism", field=FieldName.COMPUTER_SCIENCE),
    aliases=["parallel computing"],
)

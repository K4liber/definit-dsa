from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bitwise_operation import BITWISE_OPERATION
from definit_db.data.field.computer_science.code import CODE
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.loop import LOOP
from definit_db.data.field.mathematics.optimization import OPTIMIZATION
from definit_db.data.field.mathematics.performance import PERFORMANCE
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _OverOptimization(Definition):
    plain_mentions = (
        "optimized",
        "processes",
        "scale",
    )

    def _get_content(self) -> str:
        return f"""
The act of applying {OPTIMIZATION.key.get_reference()} 
beyond what is justified by the requirements.

Over-optimization can make a {PROGRAM.key.get_reference()} harder to understand and maintain, 
and may not yield meaningful {PERFORMANCE.key.get_reference(phrase="performance")} benefits.

---

A {PROGRAM.key.get_reference(phrase="program")} that processes 100 records per day is over-optimized if a developer
rewrites its simple {LOOP.key.get_reference(phrase="loop")} into obfuscated
{BITWISE_OPERATION.key.get_reference(phrase="bitwise")} tricks purely to improve the
{TIME_COMPLEXITY.key.get_reference(phrase="time complexity")} from {BIG_O_NOTATION.key.get_reference("O(n)")} to
{BIG_O_NOTATION.key.get_reference("O(n/2)")}. The theoretical gain is negligible at this scale, but the tricks make the
{CODE.key.get_reference(phrase="code")} far harder to read, debug, and extend.

:::question
A developer adds complex tricks to a {PROGRAM.key.get_reference(phrase="program")} used for only 10 records, making the {CODE.key.get_reference(phrase="code")} harder to read for a negligible gain. Which option classifies this change?
- A) Justified {OPTIMIZATION.key.get_reference(phrase="optimization")}
- B) Over-optimization
- C) Under-{OPTIMIZATION.key.get_reference(phrase="optimization")}
- D) No change
Correct: B
:::
"""


OVER_OPTIMIZATION = _OverOptimization(
    key=DefinitionKey(
        name="over-optimization",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["premature optimization"],
)

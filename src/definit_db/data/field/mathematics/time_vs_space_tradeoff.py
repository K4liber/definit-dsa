from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.auxiliary_space import AUXILIARY_SPACE
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.asymptotic_runtime import ASYMPTOTIC_RUNTIME
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.bottleneck import BOTTLENECK
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.lookup_table import LOOKUP_TABLE
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.space_complexity import SPACE_COMPLEXITY
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.trade_off import TRADE_OFF


class _TimeVsSpaceTradeOff(Definition):
    plain_mentions = (
        "direct",
        "reduces",
        "reducing",
    )

    def _get_content(self) -> str:
        return f"""
A common design {TRADE_OFF.key.get_reference(phrase="trade-off")} where improving
{TIME_COMPLEXITY.key.get_reference("time complexity")} usually requires using more 
{SPACE_COMPLEXITY.key.get_reference("space complexity")}, and reducing
{SPACE_COMPLEXITY.key.get_reference("memory usage")} may increase
{ASYMPTOTIC_RUNTIME.key.get_reference("runtime")}.

---

Suppose we need to answer many queries of the form "is value x in this fixed {COLLECTION.key.get_reference()}?"

Option A — {COMPUTATION.key.get_reference("recompute")} on every query (time-heavy):

{AUXILIARY_SPACE.key.get_reference(phrase="Extra space")}: {BIG_O_NOTATION.key.get_reference(phrase="O(1)")}

Time per query: {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} — scan all n values each time

Option B — {COMPUTATION.key.get_reference("precompute")} a {LOOKUP_TABLE.key.get_reference(phrase="lookup table")} 
(high {SPACE_COMPLEXITY.key.get_reference(phrase="space complexity")}):

{AUXILIARY_SPACE.key.get_reference(phrase="Extra space")}: {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} — {STORAGE.key.get_reference(phrase="store")} every value up front

Time per query: {BIG_O_NOTATION.key.get_reference(phrase="O(1)")} — direct lookup

Spending {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} extra {SPACE_COMPLEXITY.key.get_reference("memory")} 
(option B) reduces each query from {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} to {BIG_O_NOTATION.key.get_reference(phrase="O(1)")}. 
Which option is better depends on whether {SPACE_COMPLEXITY.key.get_reference("memory")} 
or speed is the {BOTTLENECK.key.get_reference()} for the given {PROBLEM.key.get_reference(phrase="problem")}.

:::question
Answering many membership queries by {STORAGE.key.get_reference(phrase="storing")} {RESULT.key.get_reference(phrase="results")} instead of checking again on every query illustrates what?
- A) A time vs space trade-off
- B) A {BOTTLENECK.key.get_reference(phrase="bottleneck")}
- C) A {ASYMPTOTIC_RUNTIME.key.get_reference(phrase="runtime")} that never changes
- D) Using {AUXILIARY_SPACE.key.get_reference(phrase="extra space")} without {STORAGE.key.get_reference(phrase="storing")} {RESULT.key.get_reference(phrase="results")}
Correct: A
:::
"""


TIME_VS_SPACE_TRADE_OFF = _TimeVsSpaceTradeOff(
    key=DefinitionKey(
        name="time vs space trade-off",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["space-time trade-off"],
)

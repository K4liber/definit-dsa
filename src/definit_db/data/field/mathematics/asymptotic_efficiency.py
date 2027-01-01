from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.asymptotic_behavior import ASYMPTOTIC_BEHAVIOR
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.bound import BOUND
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.logarithmic_complexity import LOGARITHMIC_COMPLEXITY
from definit_db.data.field.mathematics.resources import RESOURCES
from definit_db.data.field.mathematics.unit import UNIT


class _AsymptoticEfficiency(Definition):
    plain_mentions = ("scales",)

    def _get_content(self) -> str:
        return f"""
A notion of {EFFICIENCY.key.get_reference("efficiency")} that focuses on the 
{ASYMPTOTIC_BEHAVIOR.key.get_reference("asymptotic behavior")} of {RESOURCES.key.get_reference(phrase="resource")}
usage as 
{INPUT_DATA.key.get_reference("input")} size grows.

It is commonly expressed using {BIG_O_NOTATION.key.get_reference("Big O notation")}.

---

Compare two {ALGORITHM.key.get_reference("algorithms")}: one with {BIG_O_NOTATION.key.get_reference(phrase="O(n)")}
{RESOURCES.key.get_reference(phrase="resource")} usage and one with
{LOGARITHMIC_COMPLEXITY.key.get_reference(phrase="O(log n)")}:

When n = 10: {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} is about 10 {UNIT.key.get_reference(phrase="units")}, while {LOGARITHMIC_COMPLEXITY.key.get_reference(phrase="O(log n)")} is about 4
{UNIT.key.get_reference(phrase="units")}.

When n = 1 000: {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} is about 1 000 {UNIT.key.get_reference(phrase="units")}, while {LOGARITHMIC_COMPLEXITY.key.get_reference(phrase="O(log n)")} is
about 10 {UNIT.key.get_reference(phrase="units")}.

When n = 1 000 000: {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} is about 1 000 000 {UNIT.key.get_reference(phrase="units")}, while
{LOGARITHMIC_COMPLEXITY.key.get_reference(phrase="O(log n)")} is about 20 {UNIT.key.get_reference(phrase="units")}.

For small n the difference is negligible. As n grows, it becomes decisive — the
{LOGARITHMIC_COMPLEXITY.key.get_reference(phrase="O(log n)")}
{ALGORITHM.key.get_reference(phrase="algorithm")} uses a tiny fraction of the
{RESOURCES.key.get_reference(phrase="resources")} of the {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} one. Asymptotic
efficiency captures exactly this: how {RESOURCES.key.get_reference(phrase="resource")} usage scales as n grows without
{BOUND.key.get_reference(phrase="bound")}.

:::question
How is asymptotic efficiency commonly expressed?
- A) In seconds
- B) Using {BIG_O_NOTATION.key.get_reference(phrase="Big O notation")}, focusing on the {ASYMPTOTIC_BEHAVIOR.key.get_reference(phrase="asymptotic behavior")} of {RESOURCES.key.get_reference(phrase="resource")} usage as {INPUT_DATA.key.get_reference(phrase="input")} size grows
- C) In {UNIT.key.get_reference(phrase="units")} of {RESOURCES.key.get_reference(phrase="resources")}
- D) In {UNIT.key.get_reference(phrase="units")} of {INPUT_DATA.key.get_reference(phrase="input")}
Correct: B
:::
"""


ASYMPTOTIC_EFFICIENCY = _AsymptoticEfficiency(
    key=DefinitionKey(
        name="asymptotic efficiency",
        field=FieldName.MATHEMATICS,
    )
)

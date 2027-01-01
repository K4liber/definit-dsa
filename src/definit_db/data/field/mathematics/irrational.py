from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.decimal_expansion import DECIMAL_EXPANSION
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.pi import PI
from definit_db.data.field.mathematics.real_number import REAL_NUMBER


class _Irrational(Definition):
    def _get_content(self) -> str:
        return f"""
An {REAL_NUMBER.key.get_reference(phrase="real number")} that cannot be written as a ratio of two
{INTEGER.key.get_reference(phrase="integers")}. Equivalently, it is a number
whose {DECIMAL_EXPANSION.key.get_reference(phrase="decimal expansion")} never terminates
and never falls into a repeating pattern.

---

√2 ≈ 1.41421356... is irrational: its {DECIMAL_EXPANSION.key.get_reference(phrase="decimal expansion")}
continues forever with no repeating block, and no fraction of
two {INTEGER.key.get_reference(phrase="integers")} exactly equals it. By contrast, 0.5 = 1/2 and 0.333... = 1/3 are not
irrational, since each can be written as a ratio of {INTEGER.key.get_reference(phrase="integers")}.
The number {PI.key.get_reference(phrase="π")} ≈ 3.14159... is irrational as well.

:::question
In this example, why is √2 irrational?
- A) Because it is negative
- B) Because its {DECIMAL_EXPANSION.key.get_reference(phrase="decimal expansion")} never terminates and never repeats
- C) Because it is an {INTEGER.key.get_reference(phrase="integer")}
- D) Because its {DECIMAL_EXPANSION.key.get_reference(phrase="decimal expansion")} terminates
Correct: B
:::
"""


IRRATIONAL = _Irrational(
    key=DefinitionKey(
        name="irrational",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["irrational number"],
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.circumference import CIRCUMFERENCE
from definit_db.data.field.mathematics.constant import CONSTANT
from definit_db.data.field.mathematics.diameter import DIAMETER
from definit_db.data.field.mathematics.pi import PI


class _MathematicalConstant(Definition):
    def _get_content(self) -> str:
        return f"""
A {CONSTANT.key.get_reference()} whose value follows from a mathematical definition and is therefore the same
everywhere: it does not depend on the situation in which it is used and it does not change over time. Well-known
examples are {PI.key.get_reference(phrase="π")} (≈ 3.14159), e (≈ 2.71828), and the golden ratio (≈ 1.61803).

---

The ratio of a circle's {CIRCUMFERENCE.key.get_reference()} to its {DIAMETER.key.get_reference()}
is a mathematical constant: it equals
{PI.key.get_reference(phrase="π")} for every circle,
whether the circle is drawn on paper or is the size of a planet. In contrast, the {CONSTANT.key.get_reference()}
"number of days in a week" is not a mathematical constant, because its value
comes from a convention and not from
a mathematical definition.

:::question
If a circle becomes twice as large, what happens to the ratio of its {CIRCUMFERENCE.key.get_reference(phrase="circumference")} to its {DIAMETER.key.get_reference(phrase="diameter")}?
- A) It becomes twice as large
- B) It halves
- C) It stays {PI.key.get_reference(phrase="π")}
- D) It becomes 2{PI.key.get_reference(phrase="π")}
Correct: C
:::
"""


MATHEMATICAL_CONSTANT = _MathematicalConstant(
    key=DefinitionKey(
        name="mathematical constant",
        field=FieldName.MATHEMATICS,
    ),
)

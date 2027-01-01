from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.integer import INTEGER


class _ModuloOperation(Definition):
    forms = ("modulus",)

    def _get_content(self) -> str:
        return f"""
For an {INTEGER.key.get_reference(phrase="integer")} a and a positive
{INTEGER.key.get_reference(phrase="integer")} m, the modulo operation gives the remainder when a is divided by m.
The number m is the modulus. The remainder is at least 0 and less than m.

---

`17 mod 5 = 2` because `17 = 3 × 5 + 2`. With the same modulus, `22 mod 5` also gives 2.

:::question
For an {INTEGER.key.get_reference(phrase="integer")} a and a positive {INTEGER.key.get_reference(phrase="integer")} m, the modulo operation gives the remainder when a is divided by m. What is 24 mod 5?
- A) 1
- B) 2
- C) 3
- D) 4
Correct: D
:::
"""


MODULO_OPERATION = _ModuloOperation(
    key=DefinitionKey(name="modulo operation", field=FieldName.MATHEMATICS),
    aliases=("mod", "modulo"),
)

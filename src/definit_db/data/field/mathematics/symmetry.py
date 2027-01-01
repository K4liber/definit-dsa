from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.palindrome import PALINDROME
from definit_db.data.field.mathematics.reflection import REFLECTION
from definit_db.data.field.mathematics.relation import RELATION
from definit_db.data.field.mathematics.rotation import ROTATION
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.transformation import TRANSFORMATION


class _Symmetry(Definition):
    forms = ("symmetric",)
    plain_mentions = ("leaves",)

    def _get_content(self) -> str:
        return f"""
Symmetry is a {RELATION.key.get_reference(phrase="relation")} between an {OBJECT.key.get_reference(phrase="object")} and
an {OPERATION.key.get_reference(phrase="operation")} where applying the
{OPERATION.key.get_reference(phrase="operation")} leaves the {OBJECT.key.get_reference(phrase="object")} unchanged in
the aspects being considered. A symmetric {OBJECT.key.get_reference(phrase="object")} therefore has a form or behavior
that is preserved under some {TRANSFORMATION.key.get_reference(phrase="transformation")}, such as
{REFLECTION.key.get_reference(phrase="reflection")}, {ROTATION.key.get_reference(phrase="rotation")}, or exchange
of parts.

---

A {PALINDROME.key.get_reference(phrase="palindrome")} exhibits symmetry under the
{OPERATION.key.get_reference(phrase="operation")} of reversal: reversing the
{SEQUENCE.key.get_reference(phrase="sequence")} (1, 2, 3, 2, 1) leaves it
unchanged. In contrast, reversing the {SEQUENCE.key.get_reference(phrase="sequence")} (1, 2, 3) yields (3, 2, 1),
which is different from the original, so this
{SEQUENCE.key.get_reference(phrase="sequence")} does not exhibit symmetry under
reversal.

:::question
In this example, why does the {PALINDROME.key.get_reference(phrase="palindrome")} exhibit symmetry?
- A) Because every {OPERATION.key.get_reference(phrase="operation")} changes it
- B) Because reversing the {SEQUENCE.key.get_reference(phrase="sequence")} — an {OPERATION.key.get_reference(phrase="operation")} — leaves it unchanged
- C) Because it has five {ITEM.key.get_reference(phrase="elements")}
- D) Because it contains 3
Correct: B
:::
"""


SYMMETRY = _Symmetry(
    key=DefinitionKey(
        name="symmetry",
        field=FieldName.MATHEMATICS,
    )
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.bijection import BIJECTION
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.relation import RELATION


class _Isomorphism(Definition):
    forms = ("isomorphic",)

    def _get_content(self) -> str:
        return f"""
An isomorphism is a structure-preserving {BIJECTION.key.get_reference(phrase="bijection")} between two 
{OBJECT.key.get_reference(phrase="objects")}. It pairs {ITEM.key.get_reference(phrase="elements")} one-to-one while
preserving the 
{RELATION.key.get_reference(phrase="relations")} or {OPERATION.key.get_reference(phrase="operations")} that are 
relevant to the {OBJECT.key.get_reference(phrase="objects")} being compared.

---

Addition on {INTEGER.key.get_reference(phrase="integers")} is isomorphic to addition on even
{INTEGER.key.get_reference(phrase="integers")} via the
{BIJECTION.key.get_reference(phrase="bijection")} f(n) = 2n:

  f(a + b) = 2(a + b) = 2a + 2b = f(a) + f(b)

The {OPERATION.key.get_reference(phrase="operation")} is preserved — both structures behave identically
under their respective additions.

:::question
In this example, why are the two additions isomorphic via the {BIJECTION.key.get_reference(phrase="bijection")} f(n) = 2n?
- A) Because both have the same {OBJECT.key.get_reference(phrase="objects")}
- B) Because f is structure-preserving: f(a + b) = f(a) + f(b), so the {OPERATION.key.get_reference(phrase="operation")} is preserved
- C) Because f is not a {FUNCTION.key.get_reference(phrase="function")}
- D) Because the {OPERATION.key.get_reference(phrase="operations")} differ
Correct: B
:::
"""


ISOMORPHISM = _Isomorphism(
    key=DefinitionKey(
        name="isomorphism",
        field=FieldName.MATHEMATICS,
    )
)

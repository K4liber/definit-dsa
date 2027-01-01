from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.item import ITEM


class _Multiplicity(Definition):
    forms = ("multiplicities",)

    def _get_content(self) -> str:
        return f"""
The multiplicity of an {ITEM.key.get_reference(phrase="item")} in a
{COLLECTION.key.get_reference(phrase="collection")} is the number of times it occurs there.

---

In the {COLLECTION.key.get_reference(phrase="collection")} `A, B, A, A`, the multiplicity of A is 3, that of B is
1, and that of C is 0.

:::question
In this example, what is the multiplicity of A?
- A) 1
- B) 2
- C) 3
- D) 0
Correct: C
:::
"""


MULTIPLICITY = _Multiplicity(
    key=DefinitionKey(name="multiplicity", field=FieldName.MATHEMATICS),
)

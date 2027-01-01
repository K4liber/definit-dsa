from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.reordering import REORDERING
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Permutation(Definition):
    forms = ("ordering", "orderings", "permutations")

    def _get_content(self) -> str:
        return f"""
A {REORDERING.key.get_reference("reordering")} of the {ITEM.key.get_reference(phrase="elements")} of a
{SEQUENCE.key.get_reference("sequence")}, i.e., the same {ITEM.key.get_reference(phrase="elements")} arranged in a
different {ORDER.key.get_reference(phrase="order")}.

---

The {SEQUENCE.key.get_reference("sequence")} "1, 2, 3" has six permutations: 
"1, 2, 3", "1, 3, 2", "2, 1, 3", "2, 3, 1", "3, 1, 2", and "3, 2, 1", each a {REORDERING.key.get_reference()} of 
the same three {ITEM.key.get_reference(phrase="elements")}.

:::question
The {SEQUENCE.key.get_reference(phrase="sequence")} `(2, 3, 1)` contains the same {ITEM.key.get_reference(phrase="elements")} as `(1, 2, 3)` in a different arrangement. Which option best classifies `(2, 3, 1)`?
- A) An arrangement
- B) A permutation
- C) A {SEQUENCE.key.get_reference(phrase="sequence")} with additional {ITEM.key.get_reference(phrase="elements")}
- D) A {SEQUENCE.key.get_reference(phrase="sequence")} with fewer {ITEM.key.get_reference(phrase="elements")}
Correct: B
:::
"""


PERMUTATION = _Permutation(
    key=DefinitionKey(
        name="permutation",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["arrangement"],
)

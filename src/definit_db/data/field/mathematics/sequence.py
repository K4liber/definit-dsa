from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.order import ORDER


class _Sequence(Definition):
    forms = ("sequences",)

    plain_mentions = ("lists",)

    def _get_content(self) -> str:
        return f"""
A {COLLECTION.key.get_reference(phrase="collection")} of {OBJECT.key.get_reference(phrase="objects")} in which
repetitions are allowed and {ORDER.key.get_reference(phrase="order")} 
matters.

---

The sequence (3, 3, 5) lists three {OBJECT.key.get_reference(phrase="objects")} where
{ORDER.key.get_reference(phrase="order")} matters,
so it is different from the sequence (5, 3, 3).

:::question
The sequences `(2, 2, 5)` and `(5, 2, 2)` contain the same {OBJECT.key.get_reference(phrase="objects")}. Which option explains why they differ?
- A) Because a sequence is a {COLLECTION.key.get_reference(phrase="collection")} in which repetitions are allowed and {ORDER.key.get_reference(phrase="order")} matters
- B) Because sequences never allow repetitions
- C) Because they contain different {OBJECT.key.get_reference(phrase="objects")}
- D) Because one of them is not a {COLLECTION.key.get_reference(phrase="collection")}
Correct: A
:::
"""


SEQUENCE = _Sequence(
    key=DefinitionKey(
        name="sequence",
        field=FieldName.MATHEMATICS,
    )
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.collection import COLLECTION
from definit_db.data.field.mathematics.definitions.fundamental.object import OBJECT
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER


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
"""


SEQUENCE = _Sequence(
    key=DefinitionKey(
        name="sequence",
        field=FieldName.MATHEMATICS,
    )
)

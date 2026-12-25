from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.collection import COLLECTION as MATH_COLLECTION
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER


class _Collection(Definition):
    forms = ("collections",)

    def _get_content(self) -> str:
        return f"""
A collection, or container, represents a mathematical {MATH_COLLECTION.key.get_reference()} of
{ITEM.key.get_reference("items")} and provides ways to work with them, such as asking how many
it holds or whether it contains a particular {ITEM.key.get_reference()}. A collection can be empty.

---

Add 3, 1, and 3 to an empty collection. If it keeps the {ORDER.key.get_reference()} in which
{ITEM.key.get_reference("items")} were added and allows duplicates, it holds 3, 1, 3.
If it does not allow duplicates, it holds only two {ITEM.key.get_reference("items")}: 3 and 1.
"""


COLLECTION = _Collection(
    key=DefinitionKey(
        name="collection",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("container",),
)

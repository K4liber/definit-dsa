from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER


class _Collection(Definition):
    forms = ("collections",)

    plain_mentions = (
        "processed",
        "variable",
    )

    def _get_content(self) -> str:
        return f"""
A grouping of a 
variable {NUMBER.key.get_reference(phrase="number")} of {ITEM.key.get_reference(phrase="items")} (possibly zero)
that belong together and need to be handled together in a controlled fashion.

---

A collection of three {ITEM.key.get_reference(phrase="items")} supports adding a new
{ITEM.key.get_reference(phrase="item")}, removing one that is no longer needed, and asking how many
{ITEM.key.get_reference(phrase="items")} it currently holds. Different kinds of collections impose different rules -
some keep the {ITEM.key.get_reference(phrase="items")} in the {ORDER.key.get_reference(phrase="order")} they were
added, some prevent duplicates - but all
of them treat the grouped {ITEM.key.get_reference(phrase="items")} as a single unit that can be processed
together.
"""


COLLECTION = _Collection(
    key=DefinitionKey(
        name="collection",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("container",),
)

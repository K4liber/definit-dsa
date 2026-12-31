from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.object import OBJECT
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _Adjacent(Definition):
    forms = (
        "adjacency",
        "neighbor",
        "neighbors",
    )

    plain_mentions = ("direct",)

    def _get_content(self) -> str:
        return f"""
Two {OBJECT.key.get_reference(phrase="objects")} are adjacent when they are next to each other according to
some {ORDER.key.get_reference(phrase="ordering")}, position, or direct connection. Adjacency is most common for
neighboring
{ITEM.key.get_reference(phrase="elements")} in a
{SEQUENCE.key.get_reference()}.

---

In the {SEQUENCE.key.get_reference(phrase="sequence")} [a, b, c, d], the {ITEM.key.get_reference(phrase="element")}
"b" is adjacent to "a" and "c", but not
to "d".
"""


ADJACENT = _Adjacent(
    key=DefinitionKey(
        name="adjacent",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("neighboring",),
)

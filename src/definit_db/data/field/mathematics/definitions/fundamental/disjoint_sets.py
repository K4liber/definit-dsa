from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.intersection import INTERSECTION
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.set import SET


class _DisjointSets(Definition):
    forms = ("disjoint",)

    def _get_content(self) -> str:
        return f"""
Two {SET.key.get_reference(phrase="sets")} are disjoint if they have no
{ITEM.key.get_reference(phrase="elements")} in common. Their
{INTERSECTION.key.get_reference(phrase="intersection")} is empty.

---

The {SET.key.get_reference(phrase="sets")} `{{1, 2}}` and `{{3, 4}}` are disjoint. The
{SET.key.get_reference(phrase="sets")} `{{1, 2}}` and `{{2, 3}}` are not, because both contain 2.
"""


DISJOINT_SETS = _DisjointSets(
    key=DefinitionKey(name="disjoint sets", field=FieldName.MATHEMATICS),
)

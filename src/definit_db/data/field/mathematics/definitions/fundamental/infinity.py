from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.bound import BOUND
from definit_db.data.field.mathematics.definitions.fundamental.collection import COLLECTION
from definit_db.data.field.mathematics.definitions.fundamental.finite_set import FINITE_SET
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.natural_number import NATURAL_NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.object import OBJECT
from definit_db.data.field.mathematics.definitions.fundamental.real_number import REAL_NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.set import SET


class _Infinity(Definition):
    forms = ("infinite",)
    plain_mentions = (
        "limit",
        "limited",
        "process",
    )

    def _get_content(self) -> str:
        return f"""
Infinity is a mathematical concept representing something without an end or limit: a quantity, process, or
{OBJECT.key.get_reference(phrase="object")} that is not limited by any {FINITE_SET.key.get_reference(phrase="finite")}
{BOUND.key.get_reference(phrase="bound")}. It is not an ordinary {NUMBER.key.get_reference(phrase="number")} in the
usual {REAL_NUMBER.key.get_reference(phrase="real-number")} system; instead, it is used to describe
{OBJECT.key.get_reference(phrase="objects")} that grow without {BOUND.key.get_reference(phrase="bound")} or a
{COLLECTION.key.get_reference(phrase="collection")} or {SET.key.get_reference(phrase="set")} that is not
{FINITE_SET.key.get_reference(phrase="finite")}.

---

The {SET.key.get_reference(phrase="set")} of {NATURAL_NUMBER.key.get_reference(phrase="natural numbers")} {{0, 1, 2,
3, ...}} is infinite — for any
{NUMBER.key.get_reference(phrase="number")} n you name, n+1 is also in the {SET.key.get_reference(phrase="set")}, so the
{SET.key.get_reference(phrase="set")} has no largest {ITEM.key.get_reference(phrase="element")} and no
{FINITE_SET.key.get_reference(phrase="finite")} {BOUND.key.get_reference(phrase="bound")}.
"""


INFINITY = _Infinity(
    key=DefinitionKey(
        name="infinity",
        field=FieldName.MATHEMATICS,
    )
)

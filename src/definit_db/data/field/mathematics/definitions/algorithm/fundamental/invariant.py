from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.list import LIST
from definit_db.data.field.mathematics.definitions.fundamental.collection import COLLECTION
from definit_db.data.field.mathematics.definitions.fundamental.condition import CONDITION
from definit_db.data.field.mathematics.definitions.fundamental.operation import OPERATION
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER


class _Invariant(Definition):
    forms = ("invariants",)

    plain_mentions = ("points",)

    def _get_content(self) -> str:
        return f"""
An invariant is a {CONDITION.key.get_reference(phrase="condition")} that must hold at specified points, such as
before and after each {OPERATION.key.get_reference(phrase="operation")} on a
{COLLECTION.key.get_reference(phrase="collection")}. It may be temporarily broken during an
{OPERATION.key.get_reference(phrase="operation")}.

---

A {LIST.key.get_reference(phrase="list")} must be in increasing {ORDER.key.get_reference(phrase="order")} after
each insertion. Inserting 3 into `1, 4` gives `1, 3, 4`, keeping that invariant.
"""


INVARIANT = _Invariant(
    key=DefinitionKey(name="invariant", field=FieldName.MATHEMATICS),
)

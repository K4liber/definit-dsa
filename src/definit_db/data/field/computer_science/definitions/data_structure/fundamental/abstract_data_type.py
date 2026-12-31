from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.data_structure.collection.fundamental.collection import (
    COLLECTION,
)
from definit_db.data.field.computer_science.definitions.fundamental.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.computer_science.definitions.fundamental.data_type import DATA_TYPE
from definit_db.data.field.computer_science.definitions.fundamental.operation import OPERATION
from definit_db.data.field.computer_science.definitions.fundamental.storage import STORAGE
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.last_in_first_out import LAST_IN_FIRST_OUT
from definit_db.data.field.mathematics.definitions.graph.edge import EDGE
from definit_db.data.field.mathematics.definitions.graph.node import NODE
from definit_db.data.field.mathematics.definitions.notations.term import TERM


class _AbstractDataType(Definition):
    plain_mentions = ("model", "point")

    def _get_content(self) -> str:
        return f"""
A mathematical model of a {DATA_TYPE.key.get_reference(phrase="data type")}, defined by its behavior from the point of
view of a user of the {DATA.key.get_reference(phrase="data")}, specifically in
{TERM.key.get_reference(phrase="terms")} of possible values, possible
{OPERATION.key.get_reference(phrase="operations")} on {DATA.key.get_reference(phrase="data")} of this
{DATA_TYPE.key.get_reference(phrase="type")}, and the behavior of these
{OPERATION.key.get_reference(phrase="operations")}.

---

For example, an abstract data type might describe a {COLLECTION.key.get_reference(phrase="container")} that supports
adding
{ITEM.key.get_reference(phrase="items")}, removing the most recently added one, and checking whether it is empty - a
{LAST_IN_FIRST_OUT.key.get_reference(phrase="last in first out")} discipline - without specifying whether the
{ITEM.key.get_reference(phrase="items")} are {STORAGE.key.get_reference(phrase="stored")} as a contiguous block of
{COMPUTER_MEMORY.key.get_reference(phrase="memory")} or as a chain of {EDGE.key.get_reference(phrase="linked")} {NODE.key.get_reference(phrase="nodes")}.
Any concrete realization that provides those {OPERATION.key.get_reference(phrase="operations")} with the agreed behavior
is a valid implementation of that abstract data type.
"""


ABSTRACT_DATA_TYPE = _AbstractDataType(
    key=DefinitionKey(
        name="abstract_data_type",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("ADT",),
)

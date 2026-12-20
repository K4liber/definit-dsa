from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.linked_list import LINKED_LIST
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.list import LIST
from definit_db.data.field.computer_science.definitions.fundamental.pointer import POINTER
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.operation import OPERATION
from definit_db.data.field.mathematics.definitions.graph.node import NODE


class _HeadInsertion(Definition):
    plain_mentions = ("called",)

    def _get_content(self) -> str:
        return f"""
Head insertion, also called prepending, is an {OPERATION.key.get_reference(phrase="operation")} that adds an
{ITEM.key.get_reference(phrase="item")} to the beginning of a {LIST.key.get_reference(phrase="list")}. In a
{LINKED_LIST.key.get_reference(phrase="linked list")}, head insertion commonly creates a new
{NODE.key.get_reference(phrase="node")}, points it to the previous first {NODE.key.get_reference(phrase="node")}, and
updates the head {POINTER.key.get_reference(phrase="pointer")} to the new {NODE.key.get_reference(phrase="node")}.

---

Given a {LINKED_LIST.key.get_reference(phrase="linked list")} `B -> C` with head pointing to `B`, head insertion of `A`
creates a new {NODE.key.get_reference(phrase="node")} `A`, points it to `B`, and moves the head
{POINTER.key.get_reference(phrase="pointer")} to `A`, yielding `A -> B -> C`. The
{ITEM.key.get_reference(phrase="item")} is now first, and the rest of the {LIST.key.get_reference(phrase="list")}
follows unchanged.
"""


HEAD_INSERTION = _HeadInsertion(
    key=DefinitionKey(
        name="head insertion",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("prepending", "prepend"),
)

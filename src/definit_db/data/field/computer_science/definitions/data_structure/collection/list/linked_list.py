from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.data_structure.collection.fundamental.collection import (
    COLLECTION,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.list import LIST
from definit_db.data.field.computer_science.definitions.fundamental.pointer import POINTER
from definit_db.data.field.computer_science.definitions.fundamental.storage import STORAGE
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER
from definit_db.data.field.mathematics.definitions.graph.edge import EDGE
from definit_db.data.field.mathematics.definitions.graph.node import NODE


class _LinkedList(Definition):
    forms = ("linked lists",)

    plain_mentions = ("pointing",)

    def _get_content(self) -> str:
        return f"""
A {LIST.key.get_reference(phrase="list")} implemented as an {ORDER.key.get_reference(phrase="ordered")} {COLLECTION.key.get_reference(phrase="collection")}
of {ITEM.key.get_reference(phrase="elements")}. Each {ITEM.key.get_reference(phrase="element")} is {STORAGE.key.get_reference(phrase="stored")} in a
{NODE.key.get_reference(phrase="node")} that contains a {POINTER.key.get_reference(phrase="reference")} to the next
{NODE.key.get_reference(phrase="node")}. Linked lists can be singly {EDGE.key.get_reference(phrase="linked")} or doubly {EDGE.key.get_reference(phrase="linked")}, depending on whether each
{NODE.key.get_reference(phrase="node")} has a {POINTER.key.get_reference(phrase="reference")} to the next
{NODE.key.get_reference(phrase="node")} only or both the next and previous {NODE.key.get_reference(phrase="nodes")}.

---

For example, a singly linked list holding the values 7, 9, and 2 consists of three
{NODE.key.get_reference(phrase="nodes")}: the first {STORAGE.key.get_reference(phrase="stores")} 7 and a {EDGE.key.get_reference(phrase="link")} to the
second, the second {STORAGE.key.get_reference(phrase="stores")} 9 and a {EDGE.key.get_reference(phrase="link")} to
the third, and the third {STORAGE.key.get_reference(phrase="stores")} 2 with a {EDGE.key.get_reference(phrase="link")} pointing to nothing (the end of the
{LIST.key.get_reference(phrase="list")}). Starting from the first {NODE.key.get_reference(phrase="node")} and following
each {EDGE.key.get_reference(phrase="link")} visits the values in {ORDER.key.get_reference(phrase="order")}. In a
doubly linked list, each
{NODE.key.get_reference(phrase="node")} would also
carry a backward {EDGE.key.get_reference(phrase="link")} to the previous {NODE.key.get_reference(phrase="node")}.
"""


LINKED_LIST = _LinkedList(
    key=DefinitionKey(
        name="linked_list",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

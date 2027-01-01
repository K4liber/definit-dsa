from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.code import CODE
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.linked_list import LINKED_LIST
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.object import OBJECT
from definit_db.data.field.computer_science.pointer import POINTER
from definit_db.data.field.mathematics.node import NODE


class _Null(Definition):
    plain_mentions = ("points", "set")

    def _get_content(self) -> str:
        return f"""
A special value that represents "no value" or 
"no {OBJECT.key.get_reference(phrase="object")}".

It is often used to indicate that a {POINTER.key.get_reference(phrase="pointer")} does not {POINTER.key.get_reference(phrase="refer")} to
a valid {COMPUTER_MEMORY.key.get_reference(phrase="memory")} location (i.e., it points to nothing).

---

In a {LINKED_LIST.key.get_reference(phrase="linked list")}, each {NODE.key.get_reference(phrase="node")} holds a
{POINTER.key.get_reference(phrase="pointer")} to the next {NODE.key.get_reference(phrase="node")}. The last
{NODE.key.get_reference(phrase="node")} has no successor, so its {POINTER.key.get_reference(phrase="pointer")} is set to
null to mark the end of the {LIST.key.get_reference(phrase="list")}. {CODE.key.get_reference(phrase="Code")} that
walks the
{LIST.key.get_reference(phrase="list")} checks for null to know when to stop.

:::question
In a {LINKED_LIST.key.get_reference(phrase="linked list")} A → B → C, what does the last {NODE.key.get_reference(phrase="node")}'s {POINTER.key.get_reference(phrase="pointer")} tell walking {CODE.key.get_reference(phrase="code")}?
- A) There is no next {NODE.key.get_reference(phrase="node")}; the {LIST.key.get_reference(phrase="list")} stops here
- B) {NODE.key.get_reference(phrase="Node")} A comes next
- C) {NODE.key.get_reference(phrase="Node")} C repeats
- D) The {LIST.key.get_reference(phrase="list")} has four {NODE.key.get_reference(phrase="nodes")}
Correct: A
:::
"""


NULL = _Null(
    key=DefinitionKey(
        name="null",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.abstract_data_type import ABSTRACT_DATA_TYPE
from definit_db.data.field.computer_science.collection import COLLECTION
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.finite_set import FINITE_SET
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER


class _Set(Definition):
    forms = (
        "sets",
        "setting",
        "unset",
        "settings",
    )

    plain_mentions = (
        "testing",
        "tests",
        "types",
    )

    def _get_content(self) -> str:
        return f"""
A set is an {ABSTRACT_DATA_TYPE.key.get_reference(phrase="abstract data type")} that can {STORAGE.key.get_reference(phrase="store")} 
{DISTINCTNESS.key.get_reference(phrase="distinct")} values, without any particular
{ORDER.key.get_reference(phrase="order")}. It is a {COMPUTER.key.get_reference(phrase="computer")} 
implementation of the mathematical concept of a {FINITE_SET.key.get_reference(phrase="finite set")}. Unlike most 
other {COLLECTION.key.get_reference(phrase="collection")} types, rather than retrieving a specific 
{ITEM.key.get_reference(phrase="element")} from a set, one typically tests a value for membership in a set.

---

For example, a set might {STORAGE.key.get_reference(phrase="store")} the registered usernames {{"alice", "bob", "carol"}}. Adding "alice" again has no 
effect, since a value can appear at most once. The main {OPERATION.key.get_reference(phrase="operation")} is 
testing whether a name belongs to the set: asking "is bob a member?" returns yes, while "is dan a member?" 
returns no.

:::question
You add 'alice' again to a set that already {STORAGE.key.get_reference(phrase="stores")} {{'alice', 'bob', 'carol'}}. What happens?
- A) The set now holds alice twice
- B) The set is cleared
- C) Nothing: a set {STORAGE.key.get_reference(phrase="stores")} only {DISTINCTNESS.key.get_reference(phrase="distinct")} values
- D) An error always occurs
Correct: C
:::
"""


SET = _Set(
    key=DefinitionKey(
        name="set",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

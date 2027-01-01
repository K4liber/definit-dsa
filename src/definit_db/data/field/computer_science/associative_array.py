from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.abstract_data_type import ABSTRACT_DATA_TYPE
from definit_db.data.field.computer_science.collection import COLLECTION
from definit_db.data.field.computer_science.key import KEY
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.map import MAP
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.mathematics.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.sorting import SORTING


class _AssociativeArray(Definition):
    forms = (
        "associative arrays",
        "maps",
        "mapped",
    )

    plain_mentions = (
        "based",
        "modeled",
    )

    def _get_content(self) -> str:
        return f"""
An {ABSTRACT_DATA_TYPE.key.get_reference(phrase="abstract data type")} that 
{MAP.key.get_reference(phrase="maps")} {KEY.key.get_reference(phrase="keys")} to values. It is a 
{COLLECTION.key.get_reference(phrase="collection")} of {KEY.key.get_reference(phrase="key")}-value pairs, where each 
{KEY.key.get_reference(phrase="key")} is {DISTINCTNESS.key.get_reference(phrase="distinct")} and is used to access 
the corresponding value. Associative arrays allow for {EFFICIENCY.key.get_reference(phrase="efficient")} 
{OPERATION.key.get_reference(phrase="operations")}: retrieval, insertion, and
deletion of values based on their 
{KEY.key.get_reference(phrase="keys")}.

---

For example, a phone book can be modeled as an associative array where each person's name serves as the
{KEY.key.get_reference(phrase="key")} and their phone number as the value. Looking up the
{KEY.key.get_reference(phrase="key")} "Alice" retrieves her number, inserting a new contact adds a new
{KEY.key.get_reference(phrase="key")}-value pair, and deleting "Alice" removes her entry. Because each
{KEY.key.get_reference(phrase="key")} must be {DISTINCTNESS.key.get_reference(phrase="distinct")}, assigning a second
number to "Alice" replaces the previous value rather than creating a duplicate entry.

:::question
An associative array maps {KEY.key.get_reference(phrase="key")} Bob to 123. After assigning Bob 456, what does lookup return?
- A) 123
- B) 456
- C) Bob
- D) Two entries
Correct: B
:::
"""


ASSOCIATIVE_ARRAY = _AssociativeArray(
    key=DefinitionKey(
        name="associative_array",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("dictionary", "map"),
)

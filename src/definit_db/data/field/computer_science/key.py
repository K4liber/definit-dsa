from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.uniqueness import UNIQUENESS


class _Key(Definition):
    forms = ("keys",)

    def _get_content(self) -> str:
        return f"""
A value used to identify, {SORTING.key.get_reference(phrase="sort")}, or look up
{DATA.key.get_reference(phrase="data")} within a
{DATA_STRUCTURE.key.get_reference(phrase="data structure")}. A key serves as a distinguishing
{ITEM.key.get_reference(phrase="item")} that determines where {DATA.key.get_reference(phrase="data")} is
{STORAGE.key.get_reference(phrase="stored")} or how it is {ORDER.key.get_reference(phrase="ordered")}, enabling
{EFFICIENCY.key.get_reference(phrase="efficient")} search, insertion, and deletion.

---

In a phone book, each person's name acts as a key: the entries are {SORTING.key.get_reference(phrase="sorted")}
alphabetically by name, so 
looking up "Smith" quickly narrows the search to the relevant section. In a {DATA.key.get_reference(phrase="data")} 
record {STORAGE.key.get_reference(phrase="storing")} student grades, the student ID number serves as the key that 
{UNIQUENESS.key.get_reference(phrase="uniquely")} identifies each record.

:::question
Student records are looked up by a {UNIQUENESS.key.get_reference(phrase="unique")} number. Which option describes what this key provides?
- A) Slower searches
- B) {RANDOMNESS.key.get_reference(phrase="Random")} access only
- C) {EFFICIENCY.key.get_reference(phrase="Efficient")} search, insertion, and deletion by determining where {DATA.key.get_reference(phrase="data")} is {STORAGE.key.get_reference(phrase="stored")} or how it is {ORDER.key.get_reference(phrase="ordered")}
- D) {DATA.key.get_reference(phrase="Data")} deletion only
Correct: C
:::
"""


KEY = _Key(
    key=DefinitionKey(
        name="key",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.authentication import AUTHENTICATION
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.data_type import DATA_TYPE
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.mathematics.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.set import SET


class _SoftwareSystem(Definition):
    plain_mentions = (
        "processes",
        "product",
        "store",
    )

    def _get_content(self) -> str:
        return f"""
A {SET.key.get_reference(phrase="set")} of {PROGRAM.key.get_reference("programs")} designed to work together as a
unified whole to serve a common purpose.
Unlike a single {PROGRAM.key.get_reference(phrase="program")}, a software system coordinates multiple
{PROGRAM.key.get_reference(phrase="programs")} that each handle a {DISTINCTNESS.key.get_reference(phrase="distinct")}
part of the overall task.

---

An online store is a software system. One {PROGRAM.key.get_reference(phrase="program")} handles user
{AUTHENTICATION.key.get_reference(phrase="authentication")}, another processes payments,
and a third manages the product catalogue. Each is its own
{PROGRAM.key.get_reference(phrase="program")}, but together they form the software system
that delivers the shopping experience.

:::question
One {PROGRAM.key.get_reference(phrase="program")} handles {AUTHENTICATION.key.get_reference(phrase="authentication")}, another payments, and a third the catalogue; together they deliver a store. Which option best classifies the combined whole?
- A) A single {PROGRAM.key.get_reference(phrase="program")}
- B) A physical component of a {COMPUTER.key.get_reference(phrase="computer")}
- C) A software system: a {SET.key.get_reference(phrase="set")} of {PROGRAM.key.get_reference(phrase="programs")} designed to work together as a unified whole
- D) A {DATA_TYPE.key.get_reference(phrase="data type")}
Correct: C
:::
"""


SOFTWARE_SYSTEM = _SoftwareSystem(
    key=DefinitionKey(
        name="software_system",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

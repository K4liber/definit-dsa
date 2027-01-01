from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.symbol import SYMBOL


class _Data(Definition):
    def _get_content(self) -> str:
        return f"""
A {COLLECTION.key.get_reference(phrase="collection")} of discrete or continuous values that convey
{INFORMATION.key.get_reference(phrase="information")}, 
describing quantities, qualities, facts, or simply {SEQUENCE.key.get_reference(phrase="sequences")} of
{SYMBOL.key.get_reference(phrase="symbols")} that may 
be further interpreted formally.

---

The numbers (72, 85, 90) are data representing three exam scores. On their own they
are just values, but when interpreted as "scores out of 100", they convey
{INFORMATION.key.get_reference(phrase="information")} about how well a group of students performed.

:::question
In this example, when do the numbers (72, 85, 90) convey {INFORMATION.key.get_reference(phrase="information")}?
- A) Always, on their own
- B) Never
- C) When interpreted as "scores out of 100": the values describe quantities that can be interpreted formally
- D) Only when numbers are large
Correct: C
:::
"""


DATA = _Data(
    key=DefinitionKey(
        name="data",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

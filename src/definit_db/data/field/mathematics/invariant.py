from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data_type import DATA_TYPE
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.order import ORDER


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

:::question
After every insertion, a {LIST.key.get_reference(phrase="list")} remains in increasing {ORDER.key.get_reference(phrase="order")}. Which option best classifies this requirement?
- A) A {CONDITION.key.get_reference(phrase="condition")} that changes after every {OPERATION.key.get_reference(phrase="operation")}
- B) A repetition
- C) An invariant: a {CONDITION.key.get_reference(phrase="condition")} that must hold at specified points, such as after each {OPERATION.key.get_reference(phrase="operation")}
- D) A {DATA_TYPE.key.get_reference(phrase="data type")}
Correct: C
:::
"""


INVARIANT = _Invariant(
    key=DefinitionKey(name="invariant", field=FieldName.MATHEMATICS),
)

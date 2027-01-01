from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Merge(Definition):
    forms = (
        "merges",
        "merged",
    )

    def _get_content(self) -> str:
        return f"""
Merge is an {OPERATION.key.get_reference()} that combines two {SEQUENCE.key.get_reference("sequences")} into a single
{SEQUENCE.key.get_reference(phrase="sequence")} by interleaving their {ITEM.key.get_reference(phrase="elements")}
while preserving the {ORDER.key.get_reference(phrase="order")} of each {INPUT_DATA.key.get_reference(phrase="input")}
{SEQUENCE.key.get_reference(phrase="sequence")}.

---

Merge the {SEQUENCE.key.get_reference("sequences")} ("1", "3") and ("2", "4") into the single
{SEQUENCE.key.get_reference(phrase="sequence")} ("1", "2", "3", "4"). The
{RESULT.key.get_reference(phrase="result")} interleaves the
{INPUT_DATA.key.get_reference(phrase="inputs")} while keeping
each {INPUT_DATA.key.get_reference(phrase="input")}'s internal {ORDER.key.get_reference(phrase="order")}: "1" still
precedes "3", and "2" still precedes "4".

:::question
In this example, what does merging the two {SEQUENCE.key.get_reference(phrase="sequences")} preserve?
- A) Nothing
- B) Only the first {ITEM.key.get_reference(phrase="elements")}
- C) The internal {ORDER.key.get_reference(phrase="order")} of each {INPUT_DATA.key.get_reference(phrase="input")} {SEQUENCE.key.get_reference(phrase="sequence")}: 1 still precedes 3 and 2 still precedes 4
- D) Only the lengths
Correct: C
:::
"""


MERGE = _Merge(
    key=DefinitionKey(
        name="merge",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["merging"],
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.outcome import OUTCOME
from definit_db.data.field.mathematics.set import SET


class _Domain(Definition):
    def _get_content(self) -> str:
        return f"""
A domain is a {SET.key.get_reference(phrase="set")} of all values for which something is defined, specifying the
{INPUT_DATA.key.get_reference(phrase="inputs")} or {ITEM.key.get_reference(phrase="elements")} over which it
{OPERATION.key.get_reference(phrase="operates")}.

---

For a six-sided die, the domain is the {SET.key.get_reference(phrase="set")} (1, 2, 3, 4, 5, 6): only those {OUTCOME.key.get_reference(phrase="outcomes")} are
possible.

:::question
A die has 8 sides, with one {OUTCOME.key.get_reference(phrase="outcome")} for each number from 1 through 8. Which {SET.key.get_reference(phrase="set")} is its domain?
- A) (1, 8)
- B) (0, 1, 2, 3, 4, 5, 6, 7)
- C) (1, 2, 3, 4, 5, 6)
- D) (1, 2, 3, 4, 5, 6, 7, 8)
Correct: D
:::
"""


DOMAIN = _Domain(
    key=DefinitionKey(
        name="domain",
        field=FieldName.MATHEMATICS,
    )
)

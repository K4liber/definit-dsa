from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.string import STRING
from definit_db.data.field.mathematics.operation import OPERATION


class _StringConcatenation(Definition):
    plain_mentions = ("space",)

    def _get_content(self) -> str:
        return f"""
The {OPERATION.key.get_reference(phrase="operation")} of joining two or more
{STRING.key.get_reference(phrase="strings")} end-to-end to form a new {STRING.key.get_reference(phrase="string")}.

---

Concatenating `foo` and `bar` yields `foobar`. Concatenating `hello`, a single space ` `, and `world` yields 
`hello world`.

:::question
What does concatenating `cat`, a single space ` `, and `dog` yield?
- A) `catdog`
- B) `cat dog`
- C) `dog cat`
- D) `dogcat`
Correct: B
:::
"""


STRING_CONCATENATION = _StringConcatenation(
    key=DefinitionKey(
        name="string concatenation",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["concatenation"],
)

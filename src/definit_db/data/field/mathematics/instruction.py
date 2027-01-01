from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.outcome import OUTCOME
from definit_db.data.field.mathematics.randomness import RANDOMNESS


class _Instruction(Definition):
    forms = ("instructions",)

    plain_mentions = ("key",)

    def _get_content(self) -> str:
        return f"""
A piece of {INFORMATION.key.get_reference(phrase="information")} that describes how something should be done.

---

"Turn the key to the right" is an instruction: a piece of
{INFORMATION.key.get_reference(phrase="information")} that tells someone how to open a lock.

:::question
Which is an instruction?
- A) Turn the key left
- B) The door is open
- C) A guess
- D) A mathematical proof
Correct: A
:::
"""


INSTRUCTION = _Instruction(
    key=DefinitionKey(
        name="instruction",
        field=FieldName.MATHEMATICS,
    )
)

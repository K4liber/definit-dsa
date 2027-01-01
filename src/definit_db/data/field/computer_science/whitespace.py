from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.mathematics.digit import DIGIT


class _Whitespace(Definition):
    plain_mentions = ("space",)

    def _get_content(self) -> str:
        return f"""
Whitespace consists of {CHARACTER.key.get_reference(phrase="characters")} that separate text or change its layout
without showing a visible mark.

---

The space between `red` and `blue` in `red blue` is whitespace. A tab or a line break is also whitespace.

:::question
Which of the following is whitespace?
- A) The letter 'r'
- B) The {DIGIT.key.get_reference(phrase="digit")} '7'
- C) The space between 'red' and 'blue'
- D) The word 'red'
Correct: C
:::
"""


WHITESPACE = _Whitespace(
    key=DefinitionKey(name="whitespace", field=FieldName.COMPUTER_SCIENCE),
)

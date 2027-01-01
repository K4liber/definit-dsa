from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.map import MAP
from definit_db.data.field.computer_science.storage import STORAGE


class _CharacterEncoding(Definition):
    plain_mentions = (
        "mapped",
        "means",
    )

    def _get_content(self) -> str:
        return f"""
A method of representing {CHARACTER.key.get_reference(phrase="characters")} as
numerical values, allowing {COMPUTER.key.get_reference(phrase="computers")} to
{STORAGE.key.get_reference(phrase="store")} and manipulate text. Character encoding schemes define the {MAP.key.get_reference(phrase="mapping")} between
{CHARACTER.key.get_reference(phrase="characters")} and their corresponding
numerical values.

---

Under one encoding, the {CHARACTER.key.get_reference(phrase="character")} `A` is assigned the
number 65, `B` is assigned 66, and so on. {STORAGE.key.get_reference(phrase="Storing")} the text `AB` then means {STORAGE.key.get_reference(phrase="storing")}
the two numbers 65 and 66, which can later be mapped back to the original
{CHARACTER.key.get_reference(phrase="characters")}.

:::question
Under the same encoding, what does {STORAGE.key.get_reference(phrase="storing")} the text `BA` represent?
- A) {STORAGE.key.get_reference(phrase="Storing")} the two numbers 65 and 66
- B) {STORAGE.key.get_reference(phrase="Storing")} the two numbers 66 and 65
- C) {STORAGE.key.get_reference(phrase="Storing")} one number 131
- D) {STORAGE.key.get_reference(phrase="Storing")} only B
Correct: B
:::
"""


CHARACTER_ENCODING = _CharacterEncoding(
    key=DefinitionKey(
        name="character_encoding",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("charset",),
)

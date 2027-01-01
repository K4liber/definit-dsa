from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.information import INFORMATION


class _Modality(Definition):
    forms = ("modalities",)

    def _get_content(self) -> str:
        return f"""
A modality is a way in which {INFORMATION.key.get_reference(phrase="information")} is presented, such as text,
images or audio.

---

A photo and a written description of the photo give {INFORMATION.key.get_reference(phrase="information")} about
the same subject in two modalities.

:::question
In this example, what are the photo and written description two of?
- A) Modalities
- B) Languages
- C) Pictures
- D) Sounds
Correct: A
:::
"""


MODALITY = _Modality(
    key=DefinitionKey(name="modality", field=FieldName.COMPUTER_SCIENCE),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.information import INFORMATION


class _Pixel(Definition):
    forms = ("pixels",)

    plain_mentions = ("unit",)

    def _get_content(self) -> str:
        return f"""
The smallest addressable unit in a digital image, typically {STORAGE.key.get_reference(phrase="storing")}
{DATA.key.get_reference()} such as color and intensity values.

---

In a photo that is 1920 by 1080, each pixel contributes one tiny part of the
overall {INFORMATION.key.get_reference()}; changing many pixels changes what
the image looks like.

:::question
How many pixels are in a 100 × 50 image?
- A) 5,000
- B) 150
- C) 500
- D) 10,000
Correct: A
:::
"""


PIXEL = _Pixel(
    key=DefinitionKey(
        name="pixel",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

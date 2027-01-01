from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA


class _Volatile(Definition):
    plain_mentions = ("power", "meaning",)

    def _get_content(self) -> str:
        return f"""
A property of {DATA.key.get_reference()} meaning its contents are not retained when power is removed.

---

Unsaved changes in a document editor are volatile: if the power is cut before you save,
the edits disappear. Once saved, the {DATA.key.get_reference(phrase="data")} persists.

:::question
Power is cut and unsaved edits disappear while a saved file remains. Which option best classifies the unsaved edits?
- A) Keeping changes after power is removed
- B) Volatile: contents are not retained when power is removed
- C) Keeping contents unchanged
- D) A small size
Correct: B
:::
"""


VOLATILE = _Volatile(
    key=DefinitionKey(
        name="volatile",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

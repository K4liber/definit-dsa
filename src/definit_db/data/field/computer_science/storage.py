from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.mathematics.information import INFORMATION


class _Storage(Definition):
    forms = ("store", "stored", "stores", "storing")

    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
The process of keeping {DATA.key.get_reference(phrase="data")} or {INFORMATION.key.get_reference(phrase="information")} 
in a medium so that it can be accessed, read back, or modified later.

---

Writing the numbers 72, 85, and 90 into a document
so they can be read back later is an act of storage: the values persist in the document
until they are deliberately changed or removed.

:::question
If a document is deleted before its {DATA.key.get_reference(phrase="data")} can be read, was later access possible?
- A) Yes, because the document was there
- B) No, the values are unavailable later
- C) Yes, because arithmetic occurred
- D) No, because counting occurred
Correct: B
:::
"""


STORAGE = _Storage(
    key=DefinitionKey(
        name="storage",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

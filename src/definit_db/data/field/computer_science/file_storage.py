from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.disk import DISK
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.storage import STORAGE


class _FileStorage(Definition):
    def _get_content(self) -> str:
        return f"""
The persistent retention of {DATA.key.get_reference(phrase="data")} organized as named files, typically held on a
{DISK.key.get_reference(phrase="disk")}. {STORAGE.key.get_reference(phrase="Storing")}
{DATA.key.get_reference(phrase="data")} as named files lets {PROGRAM.key.get_reference(phrase="programs")} locate, read,
and update it by name rather than by physical location on the {DISK.key.get_reference(phrase="disk")}.

---

On a laptop, saving a text document places its {DATA.key.get_reference(phrase="data")} into a named file on the
{DISK.key.get_reference(phrase="disk")}. Reopening the document later reads that file back from the
{DISK.key.get_reference(phrase="disk")}, and the content survives shutdown because
{DISK.key.get_reference(phrase="disk")} {STORAGE.key.get_reference(phrase="storage")} is persistent.

:::question
A {PROGRAM.key.get_reference(phrase="program")} saves a document under the name `report` and later reads `report` again. Which option describes what file storage allows?
- A) Only write {DATA.key.get_reference(phrase="data")} once
- B) Locate, read, and update {DATA.key.get_reference(phrase="data")} by name rather than by physical location on the {DISK.key.get_reference(phrase="disk")}
- C) Access {DATA.key.get_reference(phrase="data")} only by physical location
- D) Delete all {DATA.key.get_reference(phrase="data")} on shutdown
Correct: B
:::
"""


FILE_STORAGE = _FileStorage(
    key=DefinitionKey(
        name="file storage",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

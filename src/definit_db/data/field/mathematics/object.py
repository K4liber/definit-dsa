from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _Object(Definition):
    forms = ("instance", "instances", "objects")

    plain_mentions = (
        "call",
        "context",
    )

    def _get_content(self) -> str:
        return """
An object is any entity that can be considered, named, or manipulated within a mathematical context.

---

"3" can be named, compared, and used in a statement. We can call it an object.

:::question
The value 7 can be named, compared, and manipulated. Which option best classifies it?
- A) It can be considered, named, or manipulated
- B) It has a physical shape
- C) It is written in Roman numerals
- D) It changes over time
Correct: A
:::
"""


OBJECT = _Object(
    key=DefinitionKey(
        name="object",
        field=FieldName.MATHEMATICS,
    )
)

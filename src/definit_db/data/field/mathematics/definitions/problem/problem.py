from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _Problem(Definition):
    forms = ("problems",)

    def _get_content(self) -> str:
        return """
A question or a challenge defined in a formal way.

---

"Find a number that, when multiplied by itself, equals 9" is a problem.
"""


PROBLEM = _Problem(
    key=DefinitionKey(
        name="problem",
        field=FieldName.MATHEMATICS,
    )
)

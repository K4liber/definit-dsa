from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _Resources(Definition):
    def _get_content(self) -> str:
        return """
The things that are needed and used up to carry something out, such as time, space, or money. A method that
reaches the same result with fewer resources is better, so resources are what is compared when choosing between
two methods.

---

Baking a cake uses resources: 30 minutes of time, one oven, and the ingredients. Two recipes for the same cake
can be compared by their resources, and the recipe that needs 20 minutes instead of 30 saves time.
"""


RESOURCES = _Resources(
    key=DefinitionKey(
        name="resources",
        field=FieldName.MATHEMATICS,
    ),
)

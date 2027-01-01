from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.result import RESULT


class _Resources(Definition):
    forms = ("resource",)

    plain_mentions = ("space",)

    def _get_content(self) -> str:
        return f"""
The things that are needed and used up to carry something out, such as time, space, or money. A method that
reaches the same {RESULT.key.get_reference(phrase="result")} with fewer resources is better, so resources are what
is compared when choosing between
two methods.

---

Baking a cake uses resources: 30 minutes of time, one oven, and the ingredients. Two recipes for the same cake
can be compared by their resources, and the recipe that needs 20 minutes instead of 30 saves time.

:::question
One recipe uses 20 minutes and one oven; another uses 30 minutes and the same oven. Which option identifies what the first recipe saves?
- A) The {RESULT.key.get_reference(phrase="result")}
- B) Resources: the things needed and used up to carry something out, such as time
- C) The number of cakes produced
- D) Nothing: both recipes are equally good
Correct: B
:::
"""


RESOURCES = _Resources(
    key=DefinitionKey(
        name="resources",
        field=FieldName.MATHEMATICS,
    ),
)

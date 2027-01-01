from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.symbol import SYMBOL


class _Label(Definition):
    forms = (
        "labeled",
        "labels",
        "labeling",
        "labelling",
        "unlabeled",
    )

    plain_mentions = (
        "meaning",
        "refer",
    )

    def _get_content(self) -> str:
        return f"""
A label is a name, number, or {SYMBOL.key.get_reference(phrase="symbol")}
attached to an
{OBJECT.key.get_reference(phrase="object")} to give it meaning or identify it.

---

The {OBJECT.key.get_reference(phrase="object")} "3" can be given the label "x". Here "x" is a
{SYMBOL.key.get_reference(phrase="symbol")} attached to the
{OBJECT.key.get_reference(phrase="object")} so we can refer to it by name instead of by its value.

:::question
{OBJECT.key.get_reference(phrase="Object")} 3 has label x, and {OBJECT.key.get_reference(phrase="object")} 4 has label y. Which label identifies the second {OBJECT.key.get_reference(phrase="object")}?
- A) x
- B) y
- C) 3
- D) 4
Correct: B
:::
"""


LABEL = _Label(
    key=DefinitionKey(
        name="label",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["tag"],
)

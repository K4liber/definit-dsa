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
In this example, what is "x"?
- A) The value of the {OBJECT.key.get_reference(phrase="object")}
- B) A group of {OBJECT.key.get_reference(phrase="objects")} considered together
- C) An action performed on the {OBJECT.key.get_reference(phrase="object")}
- D) A label: a {SYMBOL.key.get_reference(phrase="symbol")} attached to an {OBJECT.key.get_reference(phrase="object")} to identify it
Correct: D
:::
"""


LABEL = _Label(
    key=DefinitionKey(
        name="label",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["tag"],
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.object import OBJECT
from definit_db.data.field.mathematics.definitions.fundamental.symbol import SYMBOL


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
A label is a name, {NUMBER.key.get_reference(phrase="number")}, or {SYMBOL.key.get_reference(phrase="symbol")}
attached to an
{OBJECT.key.get_reference(phrase="object")} to give it meaning or identify it.

---

The {OBJECT.key.get_reference(phrase="object")} "3" can be given the label "x". Here "x" is a
{SYMBOL.key.get_reference(phrase="symbol")} attached to the
{OBJECT.key.get_reference(phrase="object")} so we can refer to it by name instead of by its value.
"""


LABEL = _Label(
    key=DefinitionKey(
        name="label",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["tag"],
)

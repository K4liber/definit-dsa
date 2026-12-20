from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.object import OBJECT


class _Weight(Definition):
    forms = (
        "weighted",
        "weights",
        "weighting",
    )

    def _get_content(self) -> str:
        return f"""
A {NUMBER.key.get_reference()} assigned to an {OBJECT.key.get_reference()} to express how much it counts compared
with other {OBJECT.key.get_reference(phrase="objects")}: an {OBJECT.key.get_reference()} with a larger weight counts
for more, and an {OBJECT.key.get_reference()} with weight 0 does not count at all.

---

In a student's final grade, the exam counts with weight 3 and the homework with weight 1, so the exam counts three
times as much as the homework. When three judges score a gymnast, their scores can be given weights 2, 1, and 1, so
that the first judge counts twice as much as each of the others.
"""


WEIGHT = _Weight(
    key=DefinitionKey(
        name="weight",
        field=FieldName.MATHEMATICS,
    ),
)

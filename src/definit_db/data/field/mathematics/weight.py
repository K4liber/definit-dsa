from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT


class _Weight(Definition):
    forms = (
        "weighted",
        "weights",
        "weighting",
    )

    def _get_content(self) -> str:
        return f"""
A number assigned to an {OBJECT.key.get_reference()} to express how much it counts compared
with other {OBJECT.key.get_reference(phrase="objects")}: an {OBJECT.key.get_reference()} with a larger weight counts
for more, and an {OBJECT.key.get_reference()} with weight 0 does not count at all.

---

In a student's final grade, the exam counts with weight 3 and the homework with weight 1, so the exam counts three
times as much as the homework. When three judges score a gymnast, their scores can be given weights 2, 1, and 1, so
that the first judge counts twice as much as each of the others.

:::question
Two scores, 9 and 6, have weights 2 and 1. What value do you get from multiplying each score by its weight, adding them, and dividing by 3?
- A) 7.5
- B) 8
- C) 8.5
- D) 9
Correct: B
:::
"""


WEIGHT = _Weight(
    key=DefinitionKey(
        name="weight",
        field=FieldName.MATHEMATICS,
    ),
)

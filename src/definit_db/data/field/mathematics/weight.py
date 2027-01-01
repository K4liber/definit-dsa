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
In this example, how much more does the exam count than the homework?
- A) The homework counts three times as much as the exam
- B) Both count equally
- C) The exam counts three times as much as the homework
- D) The exam does not count at all
Correct: C
:::
"""


WEIGHT = _Weight(
    key=DefinitionKey(
        name="weight",
        field=FieldName.MATHEMATICS,
    ),
)

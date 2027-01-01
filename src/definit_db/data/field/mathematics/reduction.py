from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.transformation import TRANSFORMATION


class _Reduction(Definition):
    forms = (
        "reduce",
        "reduces",
        "reductions",
        "reducing",
        "reducible",
    )

    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
Reduction is a process of {TRANSFORMATION.key.get_reference(phrase="transforming")} a 
{PROBLEM.key.get_reference()} into a simpler or smaller {INPUT_DATA.key.get_reference(phrase="instance")} of the same or a 
related {PROBLEM.key.get_reference(phrase="problem")}, often to make it easier to find a 
{SOLUTION.key.get_reference(phrase="solution")}.

---

In the {PROBLEM.key.get_reference(phrase="problem")} of finding the oldest person among a group of people, 
the reduction is to comparing the ages of two people.

:::question
In this example, what is the reduction?
- A) Writing every person's name
- B) Comparing two {INPUT_DATA.key.get_reference(phrase="instances")} without {TRANSFORMATION.key.get_reference(phrase="transforming")} either
- C) Comparing the ages of two people: {TRANSFORMATION.key.get_reference(phrase="transforming")} the {PROBLEM.key.get_reference(phrase="problem")} into a smaller {INPUT_DATA.key.get_reference(phrase="instance")}
- D) Asking each person's name
Correct: C
:::
"""


REDUCTION = _Reduction(
    key=DefinitionKey(
        name="reduction",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["problem reduction"],
)

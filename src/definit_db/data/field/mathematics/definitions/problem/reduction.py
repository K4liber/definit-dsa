from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.transformation import TRANSFORMATION
from definit_db.data.field.mathematics.definitions.problem.problem import PROBLEM
from definit_db.data.field.mathematics.definitions.problem.solution import SOLUTION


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
"""


REDUCTION = _Reduction(
    key=DefinitionKey(
        name="reduction",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["problem reduction"],
)

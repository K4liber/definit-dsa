from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.set import SET
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.subset import SUBSET
from definit_db.data.field.mathematics.subset_sum import SUBSET_SUM


class _Constraint(Definition):
    forms = (
        "constrained",
        "constraints",
        "constrains",
    )

    plain_mentions = ("operate",)

    def _get_content(self) -> str:
        return f"""
A {CONDITION.key.get_reference(phrase="condition")} or restriction that must be satisfied by any valid
{SOLUTION.key.get_reference()} to a {PROBLEM.key.get_reference()}. Constraints define
limitations within which a {SOLUTION.key.get_reference(phrase="solution")} must
operate, determining which {SOLUTION.key.get_reference(phrase="solutions")} are acceptable and which are not.

---

In the {SUBSET_SUM.key.get_reference(phrase="subset sum")} {PROBLEM.key.get_reference()} with {SET.key.get_reference(phrase="set")}
"{{3, 1, 4, 1, 5}}" and target "9", the 
constraint is that a valid {SOLUTION.key.get_reference()} must sum to exactly "9": the
{SUBSET.key.get_reference(phrase="subset")} "{{3, 1, 5}}" satisfies 
this constraint, while "{{3, 1, 4}}", which sums to "8", does not.

:::question
For the {SUBSET_SUM.key.get_reference(phrase="subset sum")} {PROBLEM.key.get_reference(phrase="problem")} with {SET.key.get_reference(phrase="set")} {{2, 4, 6, 8}} and target 10, which {SUBSET.key.get_reference(phrase="subset")} satisfies the constraint?
- A) {{2, 4}}
- B) {{4, 6}}
- C) {{2, 6}}
- D) {{4, 8}}
Correct: B
:::
"""


CONSTRAINT = _Constraint(DefinitionKey(name="constraint", field=FieldName.MATHEMATICS))

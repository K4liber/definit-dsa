from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.solution_certificate import (
    SOLUTION_CERTIFICATE,
)
from definit_db.data.field.mathematics.definitions.fundamental.integer import INTEGER
from definit_db.data.field.mathematics.definitions.fundamental.set import SET
from definit_db.data.field.mathematics.definitions.fundamental.subset import SUBSET
from definit_db.data.field.mathematics.definitions.problem.problem import PROBLEM


class _SubsetSum(Definition):
    forms = ("subset sums",)

    def _get_content(self) -> str:
        return f"""
A decision {PROBLEM.key.get_reference()} that asks: given a 
{SET.key.get_reference()} of {INTEGER.key.get_reference("integers")} and a target 
number T, does there exist a {SUBSET.key.get_reference(phrase="subset")} that sums exactly to T?

---

{SET.key.get_reference()} S = {{3, 1, 4, 1, 5}},  target T = 9

Check whether any {SUBSET.key.get_reference(phrase="subset")} of S sums to 9:

  {{3, 1, 5}} → 3 + 1 + 5 = 9  ✓

Answer: yes. The {SUBSET.key.get_reference(phrase="subset")} {{3, 1, 5}} (and also {{4, 5}}) is a
{SOLUTION_CERTIFICATE.key.get_reference(phrase="witness")}.

Counter-example: S = {{2, 4, 6}},  T = 5 → no subset sums to 5, answer: no.
"""


SUBSET_SUM = _SubsetSum(
    key=DefinitionKey(
        name="subset sum",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["subset-sum problem"],
)

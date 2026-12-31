from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.combination import COMBINATION
from definit_db.data.field.mathematics.definitions.fundamental.factorial import FACTORIAL
from definit_db.data.field.mathematics.definitions.fundamental.object import OBJECT
from definit_db.data.field.mathematics.definitions.fundamental.permutation import PERMUTATION
from definit_db.data.field.mathematics.definitions.problem.problem import PROBLEM


class _Combinatorics(Definition):
    plain_mentions = ("branch",)

    def _get_content(self) -> str:
        return f"""
A branch of mathematics concerned with counting, arranging, and selecting
{OBJECT.key.get_reference("objects")}. It studies concepts such as 
{PERMUTATION.key.get_reference("permutations")}, {COMBINATION.key.get_reference("combinations")} and 
{FACTORIAL.key.get_reference("factorials")}.

---

Counting how many {PERMUTATION.key.get_reference("orderings")} exist for 3 books on a shelf, or how many 
{COMBINATION.key.get_reference("combinations")} of 2 people can be chosen from a group of 5, are both 
{PROBLEM.key.get_reference(phrase="problems")} studied in combinatorics.
"""


COMBINATORICS = _Combinatorics(
    key=DefinitionKey(
        name="combinatorics",
        field=FieldName.MATHEMATICS,
    )
)

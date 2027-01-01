from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.solution import SOLUTION


class _Heuristic(Definition):
    def _get_content(self) -> str:
        return f"""
A {FUNCTION.key.get_reference()} or strategy used in an {ALGORITHM.key.get_reference()} to guide decision-making when
finding a {SOLUTION.key.get_reference()} to a {PROBLEM.key.get_reference()}. It provides an estimate that helps the
{ALGORITHM.key.get_reference(phrase="algorithm")} make more informed choices by evaluating different options, allowing
{ALGORITHM.key.get_reference(phrase="algorithms")} to explore more promising
{PATH.key.get_reference(phrase="paths")} first and improve
{EFFICIENCY.key.get_reference(phrase="efficiency")}.

---

To quickly find a large number in the
{SEQUENCE.key.get_reference(phrase="sequence")} "3", "7", "9", a heuristic such as
"return the first number greater than "5"" yields the good-enough
{SOLUTION.key.get_reference()} "7" without examining every number, rather than
guaranteeing the largest.

:::question
Using the strategy "return the first number greater than 5" on the {SEQUENCE.key.get_reference(phrase="sequence")} 2, 4, 8, 10, which {SOLUTION.key.get_reference(phrase="solution")} is returned?
- A) 2
- B) 4
- C) 8
- D) 10
Correct: C
:::
"""


HEURISTIC = _Heuristic(
    DefinitionKey(name="heuristic", field=FieldName.MATHEMATICS),
    aliases=("heuristic function",),
)

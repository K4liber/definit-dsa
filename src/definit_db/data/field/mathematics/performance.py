from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.asymptotic_behavior import ASYMPTOTIC_BEHAVIOR
from definit_db.data.field.mathematics.complexity import COMPLEXITY
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.resources import RESOURCES
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.solution import SOLUTION


class _Performance(Definition):
    plain_mentions = ("space",)

    def _get_content(self) -> str:
        return f"""
How well an {ALGORITHM.key.get_reference()} uses {RESOURCES.key.get_reference(phrase="resources")} (such as time and
space) to produce its {RESULT.key.get_reference(phrase="result")}.
Performance is gauged by the {COMPLEXITY.key.get_reference()} of the
{RESOURCES.key.get_reference(phrase="resource")} usage, either theoretically (as
{ASYMPTOTIC_BEHAVIOR.key.get_reference(phrase="asymptotic growth")}) or empirically (as observed behavior on actual
{INPUT_DATA.key.get_reference(phrase="input data")}).

---

Two {ALGORITHM.key.get_reference(phrase="algorithms")} may both {SOLUTION.key.get_reference(phrase="solve")} the same {PROBLEM.key.get_reference()}, yet one
inspects every {ITEM.key.get_reference(phrase="element")} while the other skips ahead by halves; the second has better
performance because its {RESOURCES.key.get_reference(phrase="resource")} usage grows more slowly as the
{INPUT_DATA.key.get_reference(phrase="input")} grows.

:::question
In this example, why does the second {ALGORITHM.key.get_reference(phrase="algorithm")} have better performance?
- A) Because it is older
- B) Because it uses more memory
- C) Because it uses {RESOURCES.key.get_reference(phrase="resources")} better, as its {COMPLEXITY.key.get_reference(phrase="complexity")} grows more slowly
- D) Because it {SOLUTION.key.get_reference(phrase="solves")} a different {PROBLEM.key.get_reference(phrase="problem")}
Correct: C
:::
"""


PERFORMANCE = _Performance(
    key=DefinitionKey(
        name="performance",
        field=FieldName.MATHEMATICS,
    )
)

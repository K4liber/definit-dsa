from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Solution(Definition):
    forms = (
        "solutions",
        "solve",
        "solved",
        "solves",
        "solving",
        "solvable",
    )

    plain_mentions = ("states",)

    def _get_content(self) -> str:
        return f"""
An answer to a {PROBLEM.key.get_reference(phrase="problem")} — a value, or a
{SEQUENCE.key.get_reference(phrase="sequence")} of values, that the {PROBLEM.key.get_reference(phrase="problem")} asks
one to find. A solution states what satisfies the {PROBLEM.key.get_reference(phrase="problem")}, independent of the
method used to arrive at it.

---

The {PROBLEM.key.get_reference(phrase="problem")} "find a number that, when
multiplied by itself, equals 9" has the solution "3", since "3" multiplied by "3" equals 9.

:::question
The {PROBLEM.key.get_reference(phrase="problem")} is to find a number that, multiplied by itself, equals 16, and the value 4 satisfies it. Which option best classifies 4?
- A) The {PROBLEM.key.get_reference(phrase="problem")} itself
- B) The method used to arrive at the answer
- C) A solution: a value that satisfies the {PROBLEM.key.get_reference(phrase="problem")}, independent of the method used to arrive at it
- D) A {SEQUENCE.key.get_reference(phrase="sequence")} of values that does not satisfy the {PROBLEM.key.get_reference(phrase="problem")}
Correct: C
:::
"""


SOLUTION = _Solution(
    key=DefinitionKey(
        name="solution",
        field=FieldName.MATHEMATICS,
    )
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.finite_sequence import FINITE_SEQUENCE
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.solution import SOLUTION


class _Algorithm(Definition):
    forms = ("algorithmic", "algorithms")

    def _get_content(self) -> str:
        return f"""
A {FINITE_SEQUENCE.key.get_reference(phrase="finite sequence")} of mathematically rigorous 
{INSTRUCTION.key.get_reference(phrase="instructions")}, typically used to {SOLUTION.key.get_reference(phrase="solve")} a 
{PROBLEM.key.get_reference(phrase="problem")}.

---

To {SOLUTION.key.get_reference(phrase="solve")} the {PROBLEM.key.get_reference(phrase="problem")} of finding the larger of the two
numbers "3" and "5", an algorithm is the
{FINITE_SEQUENCE.key.get_reference(phrase="finite sequence")} of {INSTRUCTION.key.get_reference(phrase="instructions")}:
"compare "3" and "5"", then "return the larger value",
which yields "5".

:::question
An algorithm says to compare 4 and 7, then return the larger value. What does it return?
- A) 4
- B) 7
- C) 11
- D) 0
Correct: B
:::
"""


ALGORITHM = _Algorithm(
    key=DefinitionKey(
        name="algorithm",
        field=FieldName.MATHEMATICS,
    )
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.randomness import RANDOMNESS


class _SolutionCertificate(Definition):
    forms = ("certificate", "certificates", "witnesses")

    def _get_content(self) -> str:
        return f"""
A certificate is extra {INFORMATION.key.get_reference(phrase="information")} that lets someone verify a proposed
answer to a {PROBLEM.key.get_reference(phrase="problem")} without having to find the answer from scratch.

---

To show that some numbers in `2, 4, 5, 8` add up to 9, give `4, 5` as a witness. Check that both are available
and that their sum is 9.

:::question
In this example, what does the witness `4, 5` provide for the {PROBLEM.key.get_reference(phrase="problem")}?
- A) A new {PROBLEM.key.get_reference(phrase="problem")}
- B) The method to find all answers
- C) A {RANDOMNESS.key.get_reference(phrase="random")} guess
- D) Extra {INFORMATION.key.get_reference(phrase="information")} that lets someone verify the answer without finding it from scratch
Correct: D
:::
"""


SOLUTION_CERTIFICATE = _SolutionCertificate(
    key=DefinitionKey(name="solution certificate", field=FieldName.MATHEMATICS),
    aliases=("witness",),
)

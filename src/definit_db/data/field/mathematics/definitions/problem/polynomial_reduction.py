from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.complexity_theory import COMPLEXITY_THEORY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.definitions.computation.computation import COMPUTATION
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.polynomial import POLYNOMIAL
from definit_db.data.field.mathematics.definitions.fundamental.transformation import TRANSFORMATION
from definit_db.data.field.mathematics.definitions.problem.problem import PROBLEM
from definit_db.data.field.mathematics.definitions.problem.reduction import REDUCTION
from definit_db.data.field.mathematics.definitions.problem.solution import SOLUTION


class _PolynomialReduction(Definition):
    forms = ("reduced",)

    plain_mentions = (
        "called",
        "meaning",
        "means",
        "polynomially",
        "type",
    )

    def _get_content(self) -> str:
        return f"""
A polynomial reduction (also called a many-one {REDUCTION.key.get_reference(phrase="reduction")} or Karp reduction) is a
type of {REDUCTION.key.get_reference()} used in {COMPLEXITY_THEORY.key.get_reference(phrase="complexity theory")}. {PROBLEM.key.get_reference()} A
is polynomially {REDUCTION.key.get_reference(phrase="reducible")} to {PROBLEM.key.get_reference()} B if there exists a
{POLYNOMIAL.key.get_reference("polynomial")}-{TIME_COMPLEXITY.key.get_reference("time")} {COMPUTATION.key.get_reference(phrase="computable")}
{FUNCTION.key.get_reference()} that {TRANSFORMATION.key.get_reference(phrase="transforms")} any {INPUT_DATA.key.get_reference(phrase="instance")} of A into an
equivalent {INPUT_DATA.key.get_reference(phrase="instance")} of B — meaning A's answer is "yes" if and only if the
{TRANSFORMATION.key.get_reference(phrase="transformed")} B {INPUT_DATA.key.get_reference(phrase="instance")}'s answer is "yes". This is written A ≤ₚ B and is
interpreted as "A is no harder than B": an {EFFICIENCY.key.get_reference(phrase="efficient")} solver for B can be
used to {SOLUTION.key.get_reference(phrase="solve")}
A via the {TRANSFORMATION.key.get_reference(phrase="transformation")}.

---

Suppose we want to show that {PROBLEM.key.get_reference()} A {REDUCTION.key.get_reference(phrase="reduces")} to {PROBLEM.key.get_reference()} B:


{INPUT_DATA.key.get_reference(phrase="Instance")} of A → (poly-{TIME_COMPLEXITY.key.get_reference(phrase="time")} {TRANSFORMATION.key.get_reference(phrase="transformation")} f) → {INPUT_DATA.key.get_reference(phrase="Instance")} of B ->

{SOLUTION.key.get_reference(phrase="Solve")} B -> Answer for A ← (same yes/no answer) ← Answer for B


If f runs in {POLYNOMIAL.key.get_reference("polynomial")} {TIME_COMPLEXITY.key.get_reference("time")} and
preserves the yes/no answer, then A ≤ₚ B. This means B is at least as hard as A: if B were
{EFFICIENCY.key.get_reference(phrase="efficiently")} {SOLUTION.key.get_reference(phrase="solvable")}, A would be too (apply f first, then {SOLUTION.key.get_reference(phrase="solve")} B).
"""


POLYNOMIAL_REDUCTION = _PolynomialReduction(
    key=DefinitionKey(
        name="polynomial reduction",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["Karp reduction"],
)

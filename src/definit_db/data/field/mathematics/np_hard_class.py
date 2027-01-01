from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.complexity import COMPLEXITY
from definit_db.data.field.mathematics.complexity_theory import COMPLEXITY_THEORY
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.np_class import NP_CLASS
from definit_db.data.field.mathematics.p_class import P_CLASS
from definit_db.data.field.mathematics.polynomial import POLYNOMIAL
from definit_db.data.field.mathematics.polynomial_reduction import POLYNOMIAL_REDUCTION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.reduction import REDUCTION
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _NPHardClass(Definition):
    plain_mentions = (
        "means",
        "tool",
    )

    def _get_content(self) -> str:
        return f"""
A class of {PROBLEM.key.get_reference("problems")} in {COMPUTATION.key.get_reference("computational")}
{COMPLEXITY_THEORY.key.get_reference("complexity theory")} that are at least as hard as the hardest
{PROBLEM.key.get_reference(phrase="problems")} in
{NP_CLASS.key.get_reference("NP")}.
A {PROBLEM.key.get_reference(phrase="problem")} is NP-Hard if every {PROBLEM.key.get_reference(phrase="problem")} in
{NP_CLASS.key.get_reference(phrase="NP")} can be {POLYNOMIAL_REDUCTION.key.get_reference("reduced")} to it in
{POLYNOMIAL.key.get_reference("polynomial")} {TIME_COMPLEXITY.key.get_reference("time")}. This means that if we had an
{ALGORITHM.key.get_reference()} to {SOLUTION.key.get_reference("solve")} an NP-Hard
{PROBLEM.key.get_reference(phrase="problem")} {EFFICIENCY.key.get_reference("efficiently")}, we could use it to
{SOLUTION.key.get_reference("solve")} all {NP_CLASS.key.get_reference(phrase="NP")}
{PROBLEM.key.get_reference(phrase="problems")} {EFFICIENCY.key.get_reference("efficiently")}. NP-Hard
{PROBLEM.key.get_reference(phrase="problems")} are not necessarily in {NP_CLASS.key.get_reference(phrase="NP")}
themselves - they may be even harder, and it may not be possible to verify their {SOLUTION.key.get_reference("solutions")} quickly. The
{POLYNOMIAL_REDUCTION.key.get_reference(phrase="polynomial reduction")} is used as a theoretical tool to prove {COMPLEXITY.key.get_reference(phrase="hardness")}, not to
{SOLUTION.key.get_reference("solve")} {PROBLEM.key.get_reference(phrase="problems")}. The size of the
{INPUT_DATA.key.get_reference(phrase="input data")} determines the {COMPLEXITY.key.get_reference(phrase="complexity")} of
{SOLUTION.key.get_reference("solving")} NP-Hard
{PROBLEM.key.get_reference(phrase="problems")}.

---

Suppose {PROBLEM.key.get_reference()} H is NP-Hard. This means every {PROBLEM.key.get_reference()} in
{NP_CLASS.key.get_reference("NP")} can be {POLYNOMIAL_REDUCTION.key.get_reference("reduced")} to H in
{POLYNOMIAL.key.get_reference("polynomial")} {TIME_COMPLEXITY.key.get_reference("time")}:

Every {NP_CLASS.key.get_reference(phrase="NP")} {PROBLEM.key.get_reference(phrase="problem")} → (poly-{TIME_COMPLEXITY.key.get_reference(phrase="time")} {REDUCTION.key.get_reference(phrase="reduction")}) → H

In practice, proving H is NP-Hard does not require constructing a separate
{REDUCTION.key.get_reference(phrase="reduction")} from each {NP_CLASS.key.get_reference(phrase="NP")}
{PROBLEM.key.get_reference()}. Because {REDUCTION.key.get_reference(phrase="reductions")} are transitive, it
suffices to {REDUCTION.key.get_reference(phrase="reduce")} a single already-known NP-Hard {PROBLEM.key.get_reference()} to H:

Known NP-Hard {PROBLEM.key.get_reference(phrase="problem")} → (poly-{TIME_COMPLEXITY.key.get_reference(phrase="time")} {REDUCTION.key.get_reference(phrase="reduction")}) → H

↑

All of {NP_CLASS.key.get_reference(phrase="NP")} already {REDUCTION.key.get_reference(phrase="reduces")} to this

{NP_CLASS.key.get_reference(phrase="NP")}-{COMPLEXITY.key.get_reference(phrase="hardness")} does not prove that an {EFFICIENCY.key.get_reference("efficient")}
{ALGORITHM.key.get_reference()} for H cannot exist. If one did exist, every {PROBLEM.key.get_reference()} in
{NP_CLASS.key.get_reference("NP")} could be {POLYNOMIAL_REDUCTION.key.get_reference("reduced")} to H in
{POLYNOMIAL.key.get_reference("polynomial")} {TIME_COMPLEXITY.key.get_reference("time")} and then
{SOLUTION.key.get_reference("solved")} by that {ALGORITHM.key.get_reference(phrase="algorithm")}. Every
{PROBLEM.key.get_reference(phrase="problem")} in {NP_CLASS.key.get_reference(phrase="NP")} would therefore also be in
{P_CLASS.key.get_reference("P")}, implying {P_CLASS.key.get_reference(phrase="P")} =
{NP_CLASS.key.get_reference(phrase="NP")}. Whether {P_CLASS.key.get_reference(phrase="P")} equals
{NP_CLASS.key.get_reference(phrase="NP")} remains an open question.

This consequence makes such an {ALGORITHM.key.get_reference(phrase="algorithm")} important, not logically impossible. H
also does not need to be in {NP_CLASS.key.get_reference(phrase="NP")}:
{NP_CLASS.key.get_reference(phrase="NP")}-{COMPLEXITY.key.get_reference(phrase="hardness")} does not require H's own {SOLUTION.key.get_reference("solutions")} to
be verifiable in {POLYNOMIAL.key.get_reference(phrase="polynomial")} {TIME_COMPLEXITY.key.get_reference(phrase="time")}.

:::question
To prove that {PROBLEM.key.get_reference(phrase="problem")} H is NP-Hard using a known NP-Hard {PROBLEM.key.get_reference(phrase="problem")} G, which {REDUCTION.key.get_reference(phrase="reduction")} suffices?
- A) {REDUCTION.key.get_reference(phrase="Reduce")} H to G in {POLYNOMIAL.key.get_reference(phrase="polynomial")} {TIME_COMPLEXITY.key.get_reference(phrase="time")}
- B) {REDUCTION.key.get_reference(phrase="Reduce")} G to H in {POLYNOMIAL.key.get_reference(phrase="polynomial")} {TIME_COMPLEXITY.key.get_reference(phrase="time")}
- C) {SOLUTION.key.get_reference(phrase="Solve")} H in {POLYNOMIAL.key.get_reference(phrase="polynomial")} {TIME_COMPLEXITY.key.get_reference(phrase="time")}
- D) Prove that H is in {NP_CLASS.key.get_reference(phrase="NP")}
Correct: B
:::
"""


NP_HARD_CLASS = _NPHardClass(
    DefinitionKey(name="NP-Hard class", field=FieldName.MATHEMATICS),
    aliases=["NP-Hard"],
)

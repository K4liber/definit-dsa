from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.deterministic_turing_machine import DETERMINISTIC_TURING_MACHINE
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.intersection import INTERSECTION
from definit_db.data.field.mathematics.np_class import NP_CLASS
from definit_db.data.field.mathematics.np_hard_class import NP_HARD_CLASS
from definit_db.data.field.mathematics.p_class import P_CLASS
from definit_db.data.field.mathematics.polynomial import POLYNOMIAL
from definit_db.data.field.mathematics.polynomial_reduction import POLYNOMIAL_REDUCTION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.solution_certificate import SOLUTION_CERTIFICATE
from definit_db.data.field.mathematics.subset import SUBSET
from definit_db.data.field.mathematics.subset_sum import SUBSET_SUM
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _NPCompleteClass(Definition):
    def _get_content(self) -> str:
        return f"""
A class of {PROBLEM.key.get_reference("problems")} that are both in {NP_CLASS.key.get_reference("NP")} and
{NP_HARD_CLASS.key.get_reference("NP-Hard")}. A {PROBLEM.key.get_reference(phrase="problem")} is NP-Complete if: (1)
given a proposed {SOLUTION.key.get_reference()}, it can be verified by a
{DETERMINISTIC_TURING_MACHINE.key.get_reference("deterministic Turing machine")} in
{POLYNOMIAL.key.get_reference("polynomial")} {TIME_COMPLEXITY.key.get_reference("time")}, and (2) every
{PROBLEM.key.get_reference(phrase="problem")} in {NP_CLASS.key.get_reference(phrase="NP")} can be
{POLYNOMIAL_REDUCTION.key.get_reference("reduced")} to it in {POLYNOMIAL.key.get_reference(phrase="polynomial")}
{TIME_COMPLEXITY.key.get_reference(phrase="time")}. NP-Complete {PROBLEM.key.get_reference(phrase="problems")} are the
"hardest" {PROBLEM.key.get_reference(phrase="problems")} in {NP_CLASS.key.get_reference(phrase="NP")} - if any
NP-Complete {PROBLEM.key.get_reference(phrase="problem")} can be {SOLUTION.key.get_reference(phrase="solved")}
{EFFICIENCY.key.get_reference(phrase="efficiently")}, then all
{PROBLEM.key.get_reference(phrase="problems")} in {NP_CLASS.key.get_reference(phrase="NP")} can be {SOLUTION.key.get_reference(phrase="solved")}
{EFFICIENCY.key.get_reference(phrase="efficiently")}.
The size of the {INPUT_DATA.key.get_reference(phrase="input data")} affects the
{COMPUTATION.key.get_reference(phrase="computational")} difficulty.

---

{SUBSET_SUM.key.get_reference(phrase="subset sum")} is NP-Complete:

1. It is in {NP_CLASS.key.get_reference("NP")}: given a
{SOLUTION_CERTIFICATE.key.get_reference(phrase="certificate")} (a {SUBSET.key.get_reference(phrase="subset")}), a
   {DETERMINISTIC_TURING_MACHINE.key.get_reference("deterministic Turing machine")} can verify it
   sums to T in {POLYNOMIAL.key.get_reference("polynomial")} {TIME_COMPLEXITY.key.get_reference("time")}.

2. It is {NP_HARD_CLASS.key.get_reference("NP-Hard")}: every {PROBLEM.key.get_reference()} in
{NP_CLASS.key.get_reference(phrase="NP")} can be
   {POLYNOMIAL_REDUCTION.key.get_reference("reduced")} to {SUBSET_SUM.key.get_reference(phrase="subset sum")} in {POLYNOMIAL.key.get_reference(phrase="polynomial")} {TIME_COMPLEXITY.key.get_reference(phrase="time")}.

Because it satisfies both {CONDITION.key.get_reference(phrase="conditions")}, {SUBSET_SUM.key.get_reference(phrase="subset sum")} sits
at the {INTERSECTION.key.get_reference(phrase="intersection")} of
{NP_CLASS.key.get_reference(phrase="NP")} and {NP_HARD_CLASS.key.get_reference(phrase="NP-Hard")} —
the definition of NP-Complete class.

:::question
What makes a {PROBLEM.key.get_reference(phrase="problem")} NP-Complete?
- A) It is in {P_CLASS.key.get_reference(phrase="P")} only
- B) It is both in {NP_CLASS.key.get_reference(phrase="NP")} and {NP_HARD_CLASS.key.get_reference(phrase="NP-Hard")}
- C) It is {SOLUTION.key.get_reference(phrase="solvable")} in {POLYNOMIAL.key.get_reference(phrase="polynomial")} time
- D) It is not in {NP_CLASS.key.get_reference(phrase="NP")}
Correct: B
:::
"""


NP_COMPLETE_CLASS = _NPCompleteClass(
    DefinitionKey(name="NP-Complete class", field=FieldName.MATHEMATICS),
    aliases=["NP-Complete", "NP-C"],
)

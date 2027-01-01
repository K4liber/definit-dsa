from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.complexity import COMPLEXITY
from definit_db.data.field.mathematics.complexity_theory import COMPLEXITY_THEORY
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.constant import CONSTANT
from definit_db.data.field.mathematics.deterministic_turing_machine import DETERMINISTIC_TURING_MACHINE
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.polynomial import POLYNOMIAL
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _PClass(Definition):
    def _get_content(self) -> str:
        return f"""
A {COMPLEXITY.key.get_reference("complexity")} class in computational
{COMPLEXITY_THEORY.key.get_reference("complexity theory")} that contains all decision
{PROBLEM.key.get_reference("problems")} that can be {SOLUTION.key.get_reference(phrase="solved")} by a
{DETERMINISTIC_TURING_MACHINE.key.get_reference("deterministic Turing machine")} in
{POLYNOMIAL.key.get_reference("polynomial")} {TIME_COMPLEXITY.key.get_reference("time complexity")}. A
{PROBLEM.key.get_reference(phrase="problem")} is in P if there exists an {ALGORITHM.key.get_reference()} that can {SOLUTION.key.get_reference(phrase="solve")}
any {INPUT_DATA.key.get_reference(phrase="instance")} of the {PROBLEM.key.get_reference(phrase="problem")} in {TIME_COMPLEXITY.key.get_reference(phrase="time")}
{BIG_O_NOTATION.key.get_reference("O(n^k)")} for some {CONSTANT.key.get_reference(phrase="constant")} k, where n is
the size of the
{INPUT_DATA.key.get_reference(phrase="input data")}. In other words, there is a {COMPUTATION.key.get_reference()} that produces a correct
{SOLUTION.key.get_reference()} in {POLYNOMIAL.key.get_reference(phrase="polynomial")}
{TIME_COMPLEXITY.key.get_reference(phrase="time")}. {PROBLEM.key.get_reference(phrase="Problems")} in P are considered
{EFFICIENCY.key.get_reference(phrase="efficiently")} {SOLUTION.key.get_reference(phrase="solvable")} or tractable.

---

Finding the maximum {ITEM.key.get_reference("element")} in a {SEQUENCE.key.get_reference()} of n
numbers
is in P class:
a single {ITERATION.key.get_reference(phrase="pass")} compares each {ITEM.key.get_reference("element")} once, always
finishing in {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} 
{TIME_COMPLEXITY.key.get_reference("time")} —
{POLYNOMIAL.key.get_reference("polynomial")} in the size of the {INPUT_DATA.key.get_reference(phrase="input data")}.


{INPUT_DATA.key.get_reference(phrase="Input")}: [3, 1, 4, 1, 5, 9, 2, 6]  →  maximum = 9  (7 comparisons, always {BIG_O_NOTATION.key.get_reference(phrase="O(n)")})


No matter what the {INPUT_DATA.key.get_reference(phrase="input")} is, the {ALGORITHM.key.get_reference()} finishes in
{POLYNOMIAL.key.get_reference(phrase="polynomial")} {TIME_COMPLEXITY.key.get_reference(phrase="time")}.

:::question
A decision {PROBLEM.key.get_reference(phrase="problem")} is in P if what holds?
- A) It can only be verified in {POLYNOMIAL.key.get_reference(phrase="polynomial")} time
- B) It can be {SOLUTION.key.get_reference(phrase="solved")} in {CONSTANT.key.get_reference(phrase="constant")} time
- C) It has no {ALGORITHM.key.get_reference(phrase="algorithm")}
- D) There exists an {ALGORITHM.key.get_reference(phrase="algorithm")} that {SOLUTION.key.get_reference(phrase="solves")} any {INPUT_DATA.key.get_reference(phrase="instance")} in {POLYNOMIAL.key.get_reference(phrase="polynomial")} time on a {DETERMINISTIC_TURING_MACHINE.key.get_reference(phrase="deterministic Turing machine")}
Correct: D
:::
"""


P_CLASS = _PClass(
    DefinitionKey(name="P class", field=FieldName.MATHEMATICS),
    aliases=["P", "complexity class P"],
)

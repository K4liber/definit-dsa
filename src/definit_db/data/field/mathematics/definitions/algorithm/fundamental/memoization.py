from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.storage import STORAGE
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.optimization import OPTIMIZATION
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.performance import PERFORMANCE
from definit_db.data.field.mathematics.definitions.computation.computation import COMPUTATION
from definit_db.data.field.mathematics.definitions.fundamental.call import CALL
from definit_db.data.field.mathematics.definitions.fundamental.fibonacci import FIBONACCI
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT
from definit_db.data.field.mathematics.definitions.notations.term import TERM
from definit_db.data.field.mathematics.definitions.problem.overlapping_subproblems import OVERLAPPING_SUBPROBLEMS
from definit_db.data.field.mathematics.definitions.problem.recursion import RECURSION
from definit_db.data.field.mathematics.definitions.problem.solution import SOLUTION
from definit_db.data.field.mathematics.definitions.problem.subproblem import SUBPROBLEM


class _Memoization(Definition):
    plain_mentions = ("reduces",)

    def _get_content(self) -> str:
        return f"""
An {OPTIMIZATION.key.get_reference()} technique that {STORAGE.key.get_reference(phrase="stores")} the {RESULT.key.get_reference(phrase="results")} of
expensive {FUNCTION.key.get_reference()} 
{CALL.key.get_reference(phrase="calls")} and returns the {STORAGE.key.get_reference(phrase="stored")} {RESULT.key.get_reference(phrase="result")} when the
same
{INPUT_DATA.key.get_reference(phrase="inputs")} occur again. memoization is particularly 
{EFFICIENCY.key.get_reference(phrase="efficient")} for {RECURSION.key.get_reference("recursive")} 
{FUNCTION.key.get_reference("functions")} with 
{OVERLAPPING_SUBPROBLEMS.key.get_reference(phrase="overlapping subproblems")}, where the same {SUBPROBLEM.key.get_reference("subproblems")} are 
{COMPUTATION.key.get_reference(phrase="computed")} multiple times. By {STORAGE.key.get_reference(phrase="storing")} previously {COMPUTATION.key.get_reference(phrase="computed")} {SOLUTION.key.get_reference("solutions")}, memoization 
significantly reduces redundant {COMPUTATION.key.get_reference(phrase="computations")} and improves 
{PERFORMANCE.key.get_reference()}.

---

{COMPUTATION.key.get_reference(phrase="Calculating")} the {FIBONACCI.key.get_reference()} {TERM.key.get_reference(phrase="term")} "F30" through naive
{RECURSION.key.get_reference("recursion")} 
{COMPUTATION.key.get_reference(phrase="recomputes")} "F28" many times, since every {CALL.key.get_reference(phrase="call")} to "Fn" independently
{CALL.key.get_reference(phrase="calls")} "Fn-1"
and "Fn-2". 
Memoization {STORAGE.key.get_reference(phrase="stores")} each "Fn" the first time it is {COMPUTATION.key.get_reference(phrase="computed")}, so later {CALL.key.get_reference(phrase="calls")} with the 
same "n" return the {STORAGE.key.get_reference(phrase="stored")} value instead of repeating the {RECURSION.key.get_reference(phrase="recursive")}
{CALL.key.get_reference(phrase="calls")}.
"""


MEMOIZATION = _Memoization(
    key=DefinitionKey(
        name="memoization",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["memoisation", "caching"],
)

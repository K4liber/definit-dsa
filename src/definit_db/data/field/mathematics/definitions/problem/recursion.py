from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.list import LIST
from definit_db.data.field.mathematics.definitions.computation.computation import COMPUTATION
from definit_db.data.field.mathematics.definitions.fundamental.call import CALL
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.problem.base_case import BASE_CASE
from definit_db.data.field.mathematics.definitions.problem.problem import PROBLEM
from definit_db.data.field.mathematics.definitions.problem.solution import SOLUTION


class _Recursion(Definition):
    forms = ("recursing", "recursive", "recursively")

    plain_mentions = (
        "evaluations",
        "function calling",
    )

    def _get_content(self) -> str:
        return f"""
A method of {SOLUTION.key.get_reference(phrase="solving")} a {PROBLEM.key.get_reference()} where the {SOLUTION.key.get_reference()} depends on
{SOLUTION.key.get_reference(phrase="solutions")} to smaller {INPUT_DATA.key.get_reference(phrase="instances")} of the same
{PROBLEM.key.get_reference(phrase="problem")}. Recursion involves a {FUNCTION.key.get_reference()}
{CALL.key.get_reference(phrase="calling")} itself with
simpler {INPUT_DATA.key.get_reference(phrase="inputs")} until reaching a {BASE_CASE.key.get_reference(phrase="base case")}.

---

To {COMPUTATION.key.get_reference(phrase="calculate")} a sum of a {LIST.key.get_reference(phrase="list")} of {NUMBER.key.get_reference(phrase="numbers")} from 1
to n, the recursive
{FUNCTION.key.get_reference(phrase="function")} adds
n to the sum of the {NUMBER.key.get_reference(phrase="numbers")} from 1 to n-1. To {COMPUTATION.key.get_reference(phrase="calculate")} a sum up to n-1, the
{FUNCTION.key.get_reference(phrase="function")} {CALL.key.get_reference(phrase="calls")} itself with n-1. The
{BASE_CASE.key.get_reference(phrase="base case")} is when n equals 1, at which point the sum is simply 1.

On the diagram below we can see the recursive {CALL.key.get_reference(phrase="calls")} and their evaluations:


sum(5) = 5 + sum(4)

-> sum(4) = 4 + sum(3)

-> -> sum(3) = 3 + sum(2)

-> -> -> sum(2) = 2 + sum(1)

-> -> -> -> sum(1) = 1

-> -> -> sum(2) = 2 + 1 = 3

-> -> sum(3) = 3 + 3 = 6

-> sum(4) = 4 + 6 = 10


sum(5) = 5 + 10 = 15


"->" indicates a recursive {CALL.key.get_reference(phrase="call")}. {NUMBER.key.get_reference(phrase="Number")} of
arrows indicates depth of recursion. The
{BASE_CASE.key.get_reference(phrase="base case")} is reached when the {FUNCTION.key.get_reference(phrase="function")} is
{CALL.key.get_reference(phrase="called")} with 1 (no further recursive {CALL.key.get_reference(phrase="calls")} are made).
"""


RECURSION = _Recursion(
    key=DefinitionKey(
        name="recursion",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["recursive process"],
)

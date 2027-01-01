from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.constant import CONSTANT
from definit_db.data.field.mathematics.constant_factor import CONSTANT_FACTOR
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.linear_time_complexity import LINEAR_TIME_COMPLEXITY
from definit_db.data.field.mathematics.logarithm import LOGARITHM
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.problem_space import PROBLEM_SPACE
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _LogarithmicComplexity(Definition):
    plain_mentions = (
        "doubling",
        "means",
        "reduce",
        "reduces",
    )

    def _get_content(self) -> str:
        return f"""
A {TIME_COMPLEXITY.key.get_reference("time complexity")} classification where an {ALGORITHM.key.get_reference()}
performs a number of {OPERATION.key.get_reference("operations")} that grows
logarithmically with the size of the {INPUT_DATA.key.get_reference("input")}. Expressed in
{BIG_O_NOTATION.key.get_reference("Big O notation")} as O({LOGARITHM.key.get_reference(phrase="log")} n),
In the common case, logarithmic complexity means that each
{OPERATION.key.get_reference()} reduces the {PROBLEM_SPACE.key.get_reference("problem space")} by a
{CONSTANT_FACTOR.key.get_reference(phrase="constant factor")}
(typically by half). This is highly {EFFICIENCY.key.get_reference(phrase="efficient")} and commonly seen in
{ALGORITHM.key.get_reference(phrase="algorithms")} that repeatedly divide the
{PROBLEM_SPACE.key.get_reference(phrase="problem space")}. Logarithmic complexity is significantly faster than
{LINEAR_TIME_COMPLEXITY.key.get_reference(phrase="linear time complexity")}, especially for large
{INPUT_DATA.key.get_reference(phrase="inputs")}. For an {ALGORITHM.key.get_reference()} that halves the
{PROBLEM_SPACE.key.get_reference("problem space")} at each {OPERATION.key.get_reference()}, doubling the
{INPUT_DATA.key.get_reference("input")} size adds one {OPERATION.key.get_reference()}; in general, it adds a
{CONSTANT.key.get_reference(phrase="constant")} number of {OPERATION.key.get_reference(phrase="operations")}.

---

Starting with a {PROBLEM_SPACE.key.get_reference(phrase="problem space")} of n = 1,024 and halving it at each {OPERATION.key.get_reference()}:

Step 0: 1,024 {ITEM.key.get_reference(phrase="elements")}.

Step 1: 512 {ITEM.key.get_reference(phrase="elements")} (divide by 2).

Step 2: 256 {ITEM.key.get_reference(phrase="elements")} (divide by 2).

Step 3: 128 {ITEM.key.get_reference(phrase="elements")} (divide by 2).

Step 4: 64 {ITEM.key.get_reference(phrase="elements")} (divide by 2).

Step 5: 32 {ITEM.key.get_reference(phrase="elements")} (divide by 2).

Step 6: 16 {ITEM.key.get_reference(phrase="elements")} (divide by 2).

Step 7: 8 {ITEM.key.get_reference(phrase="elements")} (divide by 2).

Step 8: 4 {ITEM.key.get_reference(phrase="elements")} (divide by 2).

Step 9: 2 {ITEM.key.get_reference(phrase="elements")} (divide by 2).

Step 10: 1 {ITEM.key.get_reference(phrase="element")}, done.

10 = log₂(1 024) {OPERATION.key.get_reference("operations")} to reduce the 
entire {PROBLEM_SPACE.key.get_reference(phrase="problem space")}.
Doubling the {INPUT_DATA.key.get_reference("input")} to n = 2 048 adds just one more step (log₂(2 048) = 11).

:::question
A {PROBLEM_SPACE.key.get_reference(phrase="problem space")} starts with 256 {ITEM.key.get_reference(phrase="elements")} and halves at each {OPERATION.key.get_reference(phrase="operation")}. How many {OPERATION.key.get_reference(phrase="operations")} are needed to reach one {ITEM.key.get_reference(phrase="element")}?
- A) 6
- B) 8
- C) 16
- D) 256
Correct: B
:::
"""


LOGARITHMIC_COMPLEXITY = _LogarithmicComplexity(
    DefinitionKey(name="logarithmic complexity", field=FieldName.MATHEMATICS),
    aliases=["logarithmic time", "O(log n)"],
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.optimal_solution import OPTIMAL_SOLUTION
from definit_db.data.field.mathematics.optimization import OPTIMIZATION
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.problem_space import PROBLEM_SPACE
from definit_db.data.field.mathematics.set import SET
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.subset import SUBSET
from definit_db.data.field.mathematics.subset_sum import SUBSET_SUM


class _BruteForce(Definition):
    plain_mentions = ("type",)

    def _get_content(self) -> str:
        return f"""
A type of {ALGORITHM.key.get_reference()} that {SOLUTION.key.get_reference(phrase="solves")} a {PROBLEM.key.get_reference()} by systematically checking all
possible candidates for a {SOLUTION.key.get_reference()} until the correct one is found. Brute force
{ALGORITHM.key.get_reference(phrase="algorithms")} are straightforward and guarantee finding the
{OPTIMAL_SOLUTION.key.get_reference("optimal solution")} if one exists, but they can be
{COMPUTATION.key.get_reference(phrase="computationally")} expensive for large
{PROBLEM_SPACE.key.get_reference(phrase="problem spaces")} as they do not employ any {OPTIMIZATION.key.get_reference()}
techniques.

---

A brute-force {SOLUTION.key.get_reference()} to the {SUBSET_SUM.key.get_reference(phrase="subset sum")} 
{PROBLEM.key.get_reference()} enumerates every {SUBSET.key.get_reference(phrase="subset")} of the 
{INPUT_DATA.key.get_reference(phrase="input")} {SET.key.get_reference(phrase="set")} and checks whether its sum 
equals the target, examining all candidates without applying any {OPTIMIZATION.key.get_reference()} technique to 
skip unpromising {SUBSET.key.get_reference(phrase="subsets")}.

:::question
To {SOLUTION.key.get_reference(phrase="solve")} a {SUBSET_SUM.key.get_reference(phrase="subset-sum problem")}, an {ALGORITHM.key.get_reference(phrase="algorithm")} checks every {SUBSET.key.get_reference(phrase="subset")} one by one. Which option describes this approach?
- A) By using a {SUBSET.key.get_reference(phrase="subset")} of candidates
- B) By systematically checking all possible candidates for a {SOLUTION.key.get_reference(phrase="solution")} until the correct one is found
- C) By choosing without looking
- D) By {SOLUTION.key.get_reference(phrase="solving")} only one candidate
Correct: B
:::
"""


BRUTE_FORCE = _BruteForce(
    key=DefinitionKey(
        name="brute_force",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("brute-force search", "exhaustive search"),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.in_place_algorithm import IN_PLACE_ALGORITHM
from definit_db.data.field.computer_science.variable import VARIABLE
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.majority_element import MAJORITY_ELEMENT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.space_complexity import SPACE_COMPLEXITY
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _BoyerMooreMajorityVote(Definition):
    plain_mentions = (
        "sets",
        "unset",
    )

    def _get_content(self) -> str:
        return f"""
An {ALGORITHM.key.get_reference(phrase="algorithm")} that finds a candidate for the
{MAJORITY_ELEMENT.key.get_reference(phrase="majority element")} in a {SEQUENCE.key.get_reference(phrase="sequence")}
using a single {ITERATION.key.get_reference(phrase="pass")} through the {DATA.key.get_reference(phrase="data")}. A second
{ITERATION.key.get_reference(phrase="pass")} must verify that the candidate appears more than half the time before it is used as the
{MAJORITY_ELEMENT.key.get_reference(phrase="majority element")}. It is an
{IN_PLACE_ALGORITHM.key.get_reference(phrase="in-place algorithm")} that maintains two
{VARIABLE.key.get_reference(phrase="variables")}: a candidate {ITEM.key.get_reference(phrase="element")} and a counter.
The {ALGORITHM.key.get_reference(phrase="algorithm")} {ITERATION.key.get_reference(phrase="iterates")} through the
{SEQUENCE.key.get_reference(phrase="sequence")}; when the counter is zero it sets the current
{ITEM.key.get_reference(phrase="element")} as the candidate, then increments the counter if the current
{ITEM.key.get_reference(phrase="element")} matches the candidate or decrements it otherwise. It has a
{TIME_COMPLEXITY.key.get_reference(phrase="time complexity")} of {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} and a
{SPACE_COMPLEXITY.key.get_reference(phrase="space complexity")} of {BIG_O_NOTATION.key.get_reference(phrase="O(1)")}.

---

For the {SEQUENCE.key.get_reference(phrase="sequence")} (1, 1, 2, 2, 2), the
{ALGORITHM.key.get_reference(phrase="algorithm")} starts with candidate unset and counter 0.

Reading left to right:

- {ITEM.key.get_reference(phrase="element")} 1: candidate = 1, counter = 1

- {ITEM.key.get_reference(phrase="element")} 1: candidate = 1, counter = 2

- {ITEM.key.get_reference(phrase="element")} 2: candidate = 1, counter = 1

- {ITEM.key.get_reference(phrase="element")} 2: candidate = 1, counter = 0

- {ITEM.key.get_reference(phrase="element")} 2: candidate = 2, counter = 1

With counter above zero the surviving candidate is 2. A second {ITERATION.key.get_reference(phrase="pass")} checks that 2 appears 3 times out of 5, so
it is the {MAJORITY_ELEMENT.key.get_reference(phrase="majority element")}.

:::question
For the {SEQUENCE.key.get_reference(phrase="sequence")} (3, 1, 3), what candidate {ITEM.key.get_reference(phrase="element")} and counter remain after the scan?
- A) Candidate 3, counter 1
- B) Candidate 1, counter 1
- C) Candidate 3, counter 2
- D) Candidate 1, counter 0
Correct: A
:::
"""


BOYER_MOORE_MAJORITY_VOTE = _BoyerMooreMajorityVote(
    key=DefinitionKey(
        name="Boyer-Moore majority vote algorithm",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("Boyer-Moore voting algorithm",),
)

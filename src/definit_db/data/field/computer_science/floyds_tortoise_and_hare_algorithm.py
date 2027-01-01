from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.linked_list import LINKED_LIST
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.pointer import POINTER
from definit_db.data.field.computer_science.two_pointers_technique import TWO_POINTERS_TECHNIQUE
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.cycle import CYCLE
from definit_db.data.field.mathematics.cycle_detection import CYCLE_DETECTION
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.sorting import SORTING


class _FloydsTortoiseAndHareAlgorithm(Definition):
    plain_mentions = ("points",)

    def _get_content(self) -> str:
        return f"""
Floyd's Tortoise and Hare algorithm is a {CYCLE_DETECTION.key.get_reference(phrase="cycle detection")}
{ALGORITHM.key.get_reference(phrase="algorithm")} that uses the
{TWO_POINTERS_TECHNIQUE.key.get_reference(phrase="two pointers technique")}. One
{POINTER.key.get_reference(phrase="pointer")}, the tortoise, advances one step at a time, while the other
{POINTER.key.get_reference(phrase="pointer")}, the hare, advances two steps at a time. If the two
{POINTER.key.get_reference(phrase="pointers")} meet, a {CYCLE.key.get_reference(phrase="cycle")} exists; if the hare
reaches the end, no {CYCLE.key.get_reference(phrase="cycle")} exists. It is commonly used to detect
{CYCLE.key.get_reference(phrase="cycles")} in a {LINKED_LIST.key.get_reference(phrase="linked list")}.

---

Consider a {LINKED_LIST.key.get_reference(phrase="linked list")} whose {NODE.key.get_reference(phrase="nodes")} run A
then B then C then D, where D points back to B, forming a {CYCLE.key.get_reference(phrase="cycle")}. Both
{POINTER.key.get_reference(phrase="pointers")} start at A:

- After one step: tortoise at B, hare at C

- After two steps: tortoise at C, hare at B (having wrapped around)

- After three steps: tortoise at D, hare at D

Because the faster hare has caught the tortoise, a {CYCLE.key.get_reference(phrase="cycle")} is confirmed.

:::question
In Floyd's cycle detection {ALGORITHM.key.get_reference(phrase="algorithm")}, what does it indicate when the tortoise and hare {POINTER.key.get_reference(phrase="pointers")} meet?
- A) The {LIST.key.get_reference(phrase="list")} is empty
- B) A {CYCLE.key.get_reference(phrase="cycle")} exists
- C) No {CYCLE.key.get_reference(phrase="cycle")} exists
- D) The {LIST.key.get_reference(phrase="list")} is {SORTING.key.get_reference(phrase="sorted")}
Correct: B
:::
"""


FLOYDS_TORTOISE_AND_HARE_ALGORITHM = _FloydsTortoiseAndHareAlgorithm(
    key=DefinitionKey(
        name="Floyd's Tortoise and Hare algorithm",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("Floyd's cycle detection", "tortoise and hare"),
)

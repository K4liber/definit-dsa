from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.bitwise_operation import BITWISE_OPERATION
from definit_db.data.field.computer_science.edge_case import EDGE_CASE
from definit_db.data.field.computer_science.test_case import TEST_CASE
from definit_db.data.field.mathematics.boundary import BOUNDARY
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.divisor import DIVISOR
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.integer import INTEGER


class _SpecialCase(Definition):
    forms = ("edge cases", "special cases")

    plain_mentions = ("test",)

    def _get_content(self) -> str:
        return f"""
A particular {TEST_CASE.key.get_reference("test case")} that satisfies additional
{CONDITION.key.get_reference(phrase="conditions")}, making it a more specific situation within a broader category.

Special cases may be related to {EDGE_CASE.key.get_reference("edge cases")}, but they are not necessarily 
{BOUNDARY.key.get_reference(phrase="boundary")} {CONDITION.key.get_reference(phrase="conditions")}.

---

Within the broad category "{INTEGER.key.get_reference(phrase="integer")}", the special case "even
{INTEGER.key.get_reference(phrase="integer")}" adds the {CONDITION.key.get_reference(phrase="condition")} "{DIVISOR.key.get_reference(phrase="divisible")}
by 2". A {FUNCTION.key.get_reference()} written for all {INTEGER.key.get_reference(phrase="integers")} may need separate
handling for the even special case — for example, an {INTEGER.key.get_reference(phrase="integer")} is even exactly when
its last {BIT.key.get_reference(phrase="binary digit")} is 0, so the check can be done with a single
{BITWISE_OPERATION.key.get_reference(phrase="bitwise")} test instead of division.

:::question
In this example, what makes 'even {INTEGER.key.get_reference(phrase="integer")}' a special case?
- A) It adds the {CONDITION.key.get_reference(phrase="condition")} '{DIVISOR.key.get_reference(phrase="divisible")} by 2', making it a more specific situation
- B) It is a {BOUNDARY.key.get_reference(phrase="boundary")} {CONDITION.key.get_reference(phrase="condition")}
- C) It is an edge case
- D) It is a broader category
Correct: A
:::
"""


SPECIAL_CASE = _SpecialCase(
    key=DefinitionKey(
        name="special case",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["edge case"],
)

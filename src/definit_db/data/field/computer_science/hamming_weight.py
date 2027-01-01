from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.mathematics.set import SET


class _HammingWeight(Definition):
    def _get_content(self) -> str:
        return f"""
The Hamming weight of a {BINARY_REPRESENTATION.key.get_reference(phrase="binary representation")} is the 
number of {BIT.key.get_reference(phrase="bits")} whose value is 1.

---

The {BINARY_REPRESENTATION.key.get_reference(phrase="binary representation")} 1011 has a Hamming weight of 3, since
three of its four {BIT.key.get_reference(phrase="bits")} (the two rightmost {BIT.key.get_reference(phrase="bits")} and
the leftmost {BIT.key.get_reference(phrase="bit")}) are {SET.key.get_reference(phrase="set")} to 1.

:::question
What is the Hamming weight of the {BINARY_REPRESENTATION.key.get_reference(phrase="binary representation")} 11101?
- A) 2
- B) 3
- C) 4
- D) 5
Correct: C
:::
"""


HAMMING_WEIGHT = _HammingWeight(
    key=DefinitionKey(
        name="Hamming weight",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("population count", "popcount", "set bits"),
)

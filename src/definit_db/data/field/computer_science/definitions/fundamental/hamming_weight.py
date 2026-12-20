from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.computer_science.definitions.fundamental.bit import BIT
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.set import SET


class _HammingWeight(Definition):
    plain_mentions = ("called",)

    def _get_content(self) -> str:
        return f"""
The Hamming weight of a {BINARY_REPRESENTATION.key.get_reference(phrase="binary representation")} is the 
{NUMBER.key.get_reference(phrase="number")} of {BIT.key.get_reference(phrase="bits")} whose value is 1. It is also 
called the population count or the {NUMBER.key.get_reference(phrase="number")} of set bits.

---

The {BINARY_REPRESENTATION.key.get_reference(phrase="binary representation")} 1011 has a Hamming weight of 3, since
three of its four {BIT.key.get_reference(phrase="bits")} (the two rightmost {BIT.key.get_reference(phrase="bits")} and
the leftmost {BIT.key.get_reference(phrase="bit")}) are {SET.key.get_reference(phrase="set")} to 1.
"""


HAMMING_WEIGHT = _HammingWeight(
    key=DefinitionKey(
        name="Hamming weight",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("population count", "popcount", "set bits"),
)

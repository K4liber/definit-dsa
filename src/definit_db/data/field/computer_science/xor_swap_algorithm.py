from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bit_manipulation import BIT_MANIPULATION
from definit_db.data.field.computer_science.bitwise_operation import BITWISE_OPERATION
from definit_db.data.field.computer_science.in_place_algorithm import IN_PLACE_ALGORITHM
from definit_db.data.field.computer_science.variable import VARIABLE
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.xor import XOR


class _XorSwapAlgorithm(Definition):
    def _get_content(self) -> str:
        return f"""
The XOR swap algorithm is an {ALGORITHM.key.get_reference(phrase="algorithm")} that swaps the values of two 
{VARIABLE.key.get_reference(phrase="variables")} by applying three {XOR.key.get_reference(phrase="XOR")} 
{BITWISE_OPERATION.key.get_reference(phrase="bitwise operations")}. It is a 
{BIT_MANIPULATION.key.get_reference(phrase="bit manipulation")} technique and an 
{IN_PLACE_ALGORITHM.key.get_reference(phrase="in-place algorithm")} because it exchanges the values without using 
an additional temporary {VARIABLE.key.get_reference(phrase="variable")}.

---

Swapping two values a = 5 (0101) and b = 3 (0011) takes three {XOR.key.get_reference(phrase="XOR")} steps. First, a = a
{XOR.key.get_reference(phrase="XOR")} b becomes 0110. Second, b = a {XOR.key.get_reference(phrase="XOR")} b
becomes 0101, which is the original value of a. Third, a = a {XOR.key.get_reference(phrase="XOR")} b becomes 0011, which
is the original value of b. The values are now exchanged using only {XOR.key.get_reference(phrase="XOR")}, with no
temporary {VARIABLE.key.get_reference(phrase="variable")}.

:::question
Two {VARIABLE.key.get_reference(phrase="variables")} are exchanged using three {XOR.key.get_reference(phrase="XOR")} steps and no temporary {VARIABLE.key.get_reference(phrase="variable")}. Which option describes the {ALGORITHM.key.get_reference(phrase="algorithm")}?
- A) Using a temporary {VARIABLE.key.get_reference(phrase="variable")}
- B) By applying three {XOR.key.get_reference(phrase="XOR")} {BITWISE_OPERATION.key.get_reference(phrase="bitwise operations")} without a temporary {VARIABLE.key.get_reference(phrase="variable")}
- C) By using two temporary {VARIABLE.key.get_reference(phrase="variables")}
- D) By using extra memory
Correct: B
:::
"""


XOR_SWAP_ALGORITHM = _XorSwapAlgorithm(
    key=DefinitionKey(
        name="XOR swap algorithm",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["XOR swap"],
)

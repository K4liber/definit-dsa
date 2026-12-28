from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.array import ARRAY
from definit_db.data.field.computer_science.definitions.fundamental.auxiliary_space import AUXILIARY_SPACE
from definit_db.data.field.computer_science.definitions.fundamental.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.definitions.fundamental.operation import OPERATION
from definit_db.data.field.computer_science.definitions.fundamental.variable import VARIABLE
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.space_complexity import SPACE_COMPLEXITY
from definit_db.data.field.mathematics.definitions.fundamental.constant import CONSTANT
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.transformation import TRANSFORMATION


class _InPlaceAlgorithm(Definition):
    plain_mentions = ("meaning", "space")

    def _get_content(self) -> str:
        return f"""
An {ALGORITHM.key.get_reference(phrase="algorithm")} that {TRANSFORMATION.key.get_reference(phrase="transforms")} a 
{DATA_STRUCTURE.key.get_reference(phrase="data structure")} using only a
{CONSTANT.key.get_reference(phrase="constant")} amount of 
{AUXILIARY_SPACE.key.get_reference(phrase="auxiliary space")}, meaning it 
{OPERATION.key.get_reference(phrase="operates")} directly on the {INPUT_DATA.key.get_reference(phrase="input data")} 
rather than creating a separate copy. An in-place algorithm typically has a 
{SPACE_COMPLEXITY.key.get_reference(phrase="space complexity")} of {BIG_O_NOTATION.key.get_reference(phrase="O(1)")}, 
not counting the space used by the {INPUT_DATA.key.get_reference(phrase="input")} itself.

---

Reversing an {ARRAY.key.get_reference(phrase="array")} in place is done by swapping the first and last
{ITEM.key.get_reference(phrase="elements")}, then the second and second-to-last, and so on, moving toward the middle.
The {ARRAY.key.get_reference(phrase="array")} is modified directly, using only a single temporary
{VARIABLE.key.get_reference(phrase="variable")} to hold one
value during each swap, so the {AUXILIARY_SPACE.key.get_reference(phrase="auxiliary space")} stays
{CONSTANT.key.get_reference(phrase="constant")} regardless
of the {ARRAY.key.get_reference(phrase="array")}'s length.
"""


IN_PLACE_ALGORITHM = _InPlaceAlgorithm(
    key=DefinitionKey(
        name="in-place algorithm",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["in-place"],
)

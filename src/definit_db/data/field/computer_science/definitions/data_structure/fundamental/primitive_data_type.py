from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.data_structure.primitive.character import CHARACTER
from definit_db.data.field.computer_science.definitions.fundamental.data_type import DATA_TYPE
from definit_db.data.field.mathematics.definitions.fundamental.integer import INTEGER
from definit_db.data.field.mathematics.definitions.fundamental.interval import INTERVAL
from definit_db.data.field.mathematics.definitions.fundamental.set import SET


class _PrimitiveDataType(Definition):
    forms = ("primitive data types",)

    plain_mentions = ("unit",)

    def _get_content(self) -> str:
        return f"""
A basic {DATA_TYPE.key.get_reference(phrase="data type")} whose values are atomic and 
cannot be decomposed into simpler parts. The {SET.key.get_reference(phrase="set")} of primitive data types forms the 
foundation from which all other {DATA_TYPE.key.get_reference(phrase="data types")} are constructed.

---

For example, a primitive data type might represent truth values (with only two possible values), individual
{CHARACTER.key.get_reference(phrase="characters")},
or {INTEGER.key.get_reference(phrase="whole numbers")} within a fixed {INTERVAL.key.get_reference(phrase="range")}.
Each value of such a
{DATA_TYPE.key.get_reference(phrase="type")} is treated as an indivisible unit: unlike a composite
{DATA_TYPE.key.get_reference(phrase="type")}, it cannot be broken down into smaller named components.
"""


PRIMITIVE_DATA_TYPE = _PrimitiveDataType(
    key=DefinitionKey(
        name="primitive_data_type",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["primitive type"],
)

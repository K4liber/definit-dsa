from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.mathematics.definitions.fundamental.integer import INTEGER


class _DataSchema(Definition):
    forms = ("schema", "schemas")

    def _get_content(self) -> str:
        return f"""
A schema describes the required structure of {DATA.key.get_reference(phrase="data")}, including which fields are
allowed and which values each can hold.

---

A schema for a customer record may require a name as text and an age as a non-negative
{INTEGER.key.get_reference(phrase="integer")}. An age of `unknown` would fail this check.
"""


DATA_SCHEMA = _DataSchema(
    key=DefinitionKey(name="data schema", field=FieldName.COMPUTER_SCIENCE),
)

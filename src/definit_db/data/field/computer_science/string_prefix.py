from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.string import STRING
from definit_db.data.field.mathematics.order import ORDER


class _StringPrefix(Definition):
    forms = ("prefix", "prefixes")

    def _get_content(self) -> str:
        return f"""
A prefix of a {STRING.key.get_reference(phrase="string")} consists of its first zero or more
{CHARACTER.key.get_reference(phrase="characters")} in their original {ORDER.key.get_reference(phrase="order")}.

---

The prefixes of `cat` are the empty {STRING.key.get_reference(phrase="string")}, `c`, `ca` and `cat`. The
{STRING.key.get_reference(phrase="string")} `at` is not a prefix because it skips the first
{CHARACTER.key.get_reference(phrase="character")}.

:::question
In this example, which of the following is not a prefix of `cat`?
- A) The empty {STRING.key.get_reference(phrase="string")}
- B) `c`
- C) `ca`
- D) `at`
Correct: D
:::
"""


STRING_PREFIX = _StringPrefix(
    key=DefinitionKey(name="string prefix", field=FieldName.COMPUTER_SCIENCE),
)

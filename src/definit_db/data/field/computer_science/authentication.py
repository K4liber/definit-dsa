from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _Authentication(Definition):
    forms = ("authenticate", "authenticates", "authenticated", "authenticating")

    plain_mentions = ("store",)

    def _get_content(self) -> str:
        return """
Authentication is checking whether a user, device or service is who or what it claims to be.

---

When a user signs in to an online store, the store checks whether the password
the user enters is correct for that account.

:::question
What does authentication check?
- A) Whether a user is tall
- B) Whether a user is old
- C) Whether a user, device or service is who or what it claims to be
- D) Whether a network is available
Correct: C
:::
"""


AUTHENTICATION = _Authentication(
    key=DefinitionKey(name="authentication", field=FieldName.COMPUTER_SCIENCE),
)

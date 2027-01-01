from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT


class _Hash(Definition):
    forms = (
        "digests",
        "hash value",
        "hashes",
        "hashed",
    )

    plain_mentions = ("code",)

    def _get_content(self) -> str:
        return f"""
A hash is a fixed-size value used as a compact representation of an
{OBJECT.key.get_reference(phrase="object")} of arbitrary size.

---

The short code "a1b2c3" could serve as a hash of a long document: it is a small, fixed-size value standing in
for a much larger {OBJECT.key.get_reference(phrase="object")}.
Because the hash is much smaller than the document, two different documents may share the same hash.

:::question
In this example, what makes shared hashes possible?
- A) Because a hash is always different for one document
- B) Because documents of arbitrary size never differ
- C) Because the hash is a fixed-size value, much smaller than the {OBJECT.key.get_reference(phrase="object")} it represents
- D) Because a hash has arbitrary size
Correct: C
:::
"""


HASH = _Hash(
    key=DefinitionKey(
        name="hash",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("digest",),
)

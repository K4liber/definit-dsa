from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.hash import HASH
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.object import OBJECT


class _HashFunction(Definition):
    forms = ("hash functions",)

    plain_mentions = (
        "instance",
        "map",
        "maps",
    )

    def _get_content(self) -> str:
        return f"""
A {FUNCTION.key.get_reference(phrase="function")} that maps an {INPUT_DATA.key.get_reference(phrase="input")}
{OBJECT.key.get_reference(phrase="object")} of
arbitrary size to a {HASH.key.get_reference(phrase="hash")} (or '{HASH.key.get_reference(phrase="digest")}') of fixed
size. A good hash function makes it unlikely that two different {INPUT_DATA.key.get_reference(phrase="inputs")}
produce the same
{HASH.key.get_reference(phrase="digest")}.

---

A {FUNCTION.key.get_reference(phrase="function")} that returns the remainder of an
{INTEGER.key.get_reference(phrase="integer")} divided by 10 is a simple hash function: it maps any
{INTEGER.key.get_reference(phrase="integer")} to a fixed-size {HASH.key.get_reference(phrase="digest")} between 0 and 9.
For instance, 27 maps to 7 and 42 maps to 2. Because only ten {HASH.key.get_reference(phrase="digests")} exist,
different {INPUT_DATA.key.get_reference(phrase="inputs")} such as 7 and 17 map to the same
{HASH.key.get_reference(phrase="digest")}.

:::question
In this example, why can 7 and 17 produce the same {HASH.key.get_reference(phrase="digest")}?
- A) Because the {FUNCTION.key.get_reference(phrase="function")} is not fixed
- B) Because only ten {HASH.key.get_reference(phrase="digests")} exist for infinitely many {INPUT_DATA.key.get_reference(phrase="inputs")}
- C) Because 7 and 17 are equal
- D) Because the {HASH.key.get_reference(phrase="digest")} has arbitrary size
Correct: B
:::
"""


HASH_FUNCTION = _HashFunction(
    key=DefinitionKey(
        name="hash_function",
        field=FieldName.MATHEMATICS,
    )
)

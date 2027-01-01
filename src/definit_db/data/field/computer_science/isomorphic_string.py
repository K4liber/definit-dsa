from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.string import STRING
from definit_db.data.field.mathematics.isomorphism import ISOMORPHISM


class _IsomorphicString(Definition):
    plain_mentions = (
        "map",
        "mapping",
        "maps",
    )

    def _get_content(self) -> str:
        return f"""
Two {STRING.key.get_reference(phrase="strings")} are {ISOMORPHISM.key.get_reference(phrase="isomorphic")} when the
{CHARACTER.key.get_reference(phrase="characters")} of one {STRING.key.get_reference(phrase="string")} can be replaced to
obtain the other {STRING.key.get_reference(phrase="string")} using a consistent one-to-one mapping. This mapping is an
{ISOMORPHISM.key.get_reference(phrase="isomorphism")} between the {CHARACTER.key.get_reference(phrase="character")}
patterns of the {STRING.key.get_reference(phrase="strings")}: each {CHARACTER.key.get_reference(phrase="character")} in
the first {STRING.key.get_reference(phrase="string")} maps to exactly one
{CHARACTER.key.get_reference(phrase="character")} in the second {STRING.key.get_reference(phrase="string")}, and no two
different {CHARACTER.key.get_reference(phrase="characters")} map to the same
{CHARACTER.key.get_reference(phrase="character")}.

---

The {STRING.key.get_reference(phrase="strings")} `egg` and `add` are {ISOMORPHISM.key.get_reference(phrase="isomorphic")}: `e` maps to `a` and `g` maps to `d`, so
replacing each {CHARACTER.key.get_reference(phrase="character")} in `egg` by its partner yields `add`. The
{STRING.key.get_reference(phrase="strings")} `foo` and `bar` are not {ISOMORPHISM.key.get_reference(phrase="isomorphic")}: `f` maps to `b` and `o` maps to `a`,
but the second `o` would need to map to `r`, contradicting the one-to-one rule since `o` already maps to `a`.

:::question
What makes two {STRING.key.get_reference(phrase="strings")} {ISOMORPHISM.key.get_reference(phrase="isomorphic")}?
- A) They have the same length
- B) A consistent one-to-one mapping between their {CHARACTER.key.get_reference(phrase="characters")} changes one into the other
- C) They rhyme
- D) They are equal
Correct: B
:::
"""


ISOMORPHIC_STRING = _IsomorphicString(
    key=DefinitionKey(
        name="isomorphic string",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["string isomorphism"],
)

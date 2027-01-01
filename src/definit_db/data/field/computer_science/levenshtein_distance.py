from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.string import STRING
from definit_db.data.field.mathematics.transformation import TRANSFORMATION


class _LevenshteinDistance(Definition):
    def _get_content(self) -> str:
        return f"""
Levenshtein distance is the minimum number of
single-{CHARACTER.key.get_reference(phrase="character")} {OPERATION.key.get_reference(phrase="operations")} needed to
{TRANSFORMATION.key.get_reference(phrase="transform")} one {STRING.key.get_reference(phrase="string")} into another, where each
{OPERATION.key.get_reference(phrase="operation")} is an
insertion, deletion, or substitution.

---

The Levenshtein distance between `kitten` and `sitting` is 3: substitute `k` with `s`, substitute `e` with `i`, and 
insert `g` at the end. The distance between `flaw` and `lawn` is 2: delete `f`, and insert `n` at the end.

:::question
In this example, what is the Levenshtein distance between `kitten` and `sitting`?
- A) 2
- B) 3
- C) 4
- D) 6
Correct: B
:::
"""


LEVENSHTEIN_DISTANCE = _LevenshteinDistance(
    key=DefinitionKey(
        name="Levenshtein distance",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["edit distance"],
)

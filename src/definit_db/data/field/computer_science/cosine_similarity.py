from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.angle import ANGLE
from definit_db.data.field.mathematics.cosine import COSINE
from definit_db.data.field.mathematics.metric import METRIC
from definit_db.data.field.mathematics.perpendicular import PERPENDICULAR
from definit_db.data.field.mathematics.vector import VECTOR


class _CosineSimilarity(Definition):
    plain_mentions = (
        "based",
        "point",
        "ranges",
    )

    def _get_content(self) -> str:
        return f"""
Cosine similarity is a {METRIC.key.get_reference()} of how similar two {VECTOR.key.get_reference(phrase="vectors")}
are. It is the {COSINE.key.get_reference()} of the {ANGLE.key.get_reference()} between them, so it is based only on
that {ANGLE.key.get_reference()} and not on their lengths. Cosine similarity ranges from -1 for
{VECTOR.key.get_reference(phrase="vectors")} that point in opposite directions, through 0 for
{VECTOR.key.get_reference(phrase="vectors")} that are {PERPENDICULAR.key.get_reference()}, to 1 for
{VECTOR.key.get_reference(phrase="vectors")} that point in the same direction.

---

The {VECTOR.key.get_reference(phrase="vectors")} (1, 0) and (1, 0) have a cosine similarity of 1, because they point in
the same direction. The {VECTOR.key.get_reference(phrase="vectors")} (1, 0) and (0, 1) have a cosine similarity of 0,
because they are {PERPENDICULAR.key.get_reference()}. The {VECTOR.key.get_reference(phrase="vectors")} (1, 0) and
(2, 0) also have a cosine similarity of 1, although the second one is twice as long as the first one.

:::question
What is the cosine similarity of two {VECTOR.key.get_reference(phrase="vectors")} that point in opposite directions?
- A) 1
- B) 0
- C) -1
- D) 2
Correct: C
:::
"""


COSINE_SIMILARITY = _CosineSimilarity(
    key=DefinitionKey(
        name="cosine similarity",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

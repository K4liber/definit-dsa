from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.metric import METRIC
from definit_db.data.field.mathematics.definitions.fundamental.product import PRODUCT
from definit_db.data.field.mathematics.definitions.fundamental.vector import VECTOR


class _CosineSimilarity(Definition):
    def _get_content(self) -> str:
        return f"""
Cosine similarity is a {METRIC.key.get_reference()} of how similar two {VECTOR.key.get_reference(phrase="vectors")} are.
It is based only on the angle between them, not on their lengths. Cosine similarity is computed as the sum of the
{PRODUCT.key.get_reference(phrase="products")} of the pairs of values of the two
{VECTOR.key.get_reference(phrase="vectors")}, divided by the {PRODUCT.key.get_reference(phrase="product")} of the
lengths of the {VECTOR.key.get_reference(phrase="vectors")}. It ranges from -1 for
{VECTOR.key.get_reference(phrase="vectors")} that point in opposite directions, through 0 for
{VECTOR.key.get_reference(phrase="vectors")} that are perpendicular, to 1 for
{VECTOR.key.get_reference(phrase="vectors")} that point in the same
direction.

---

The {VECTOR.key.get_reference(phrase="vectors")} (1, 0) and (1, 0) have a cosine similarity of 1, because they point in
the same direction. The {VECTOR.key.get_reference(phrase="vectors")} (1, 0) and (0, 1) have a cosine similarity of 0,
because they are perpendicular. The {VECTOR.key.get_reference(phrase="vectors")} (1, 0) and (2, 0) also have a cosine
similarity of 1, although the second one is twice as long as the first one.
"""


COSINE_SIMILARITY = _CosineSimilarity(
    key=DefinitionKey(
        name="cosine similarity",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.cosine_similarity import COSINE_SIMILARITY
from definit_db.data.field.computer_science.embedding import EMBEDDING
from definit_db.data.field.computer_science.text_embedding import TEXT_EMBEDDING
from definit_db.data.field.mathematics.adjacent import ADJACENT
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.metric import METRIC
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.vector import VECTOR


class _NearestNeighborSearch(Definition):
    def _get_content(self) -> str:
        return f"""
Nearest neighbor search is the {PROBLEM.key.get_reference(phrase="problem")} of finding, in a
{COLLECTION.key.get_reference()} of
{VECTOR.key.get_reference(phrase="vectors")}, the {VECTOR.key.get_reference(phrase="vectors")} that are closest to a
given {VECTOR.key.get_reference(phrase="vector")} according to a {METRIC.key.get_reference(phrase="measure")}, for
example the {COSINE_SIMILARITY.key.get_reference(phrase="cosine similarity")}. In its exact form, the
{ALGORITHM.key.get_reference()} compares the given {VECTOR.key.get_reference(phrase="vector")} with every
{VECTOR.key.get_reference(phrase="vector")} of the {COLLECTION.key.get_reference(phrase="collection")} and selects the
closest ones. This is slow for large {COLLECTION.key.get_reference(phrase="collections")}. Therefore, approximate
variants are used, which find almost always nearly the same {ADJACENT.key.get_reference(phrase="neighbors")}, but much faster.

---

A {COLLECTION.key.get_reference(phrase="collection")} contains the
{TEXT_EMBEDDING.key.get_reference(phrase="text embeddings")} of one million help articles. For the
{EMBEDDING.key.get_reference()} of a user question, the nearest neighbor search returns the 5 articles with the highest
{COSINE_SIMILARITY.key.get_reference(phrase="cosine similarity")} to the question. Comparing the question with all one
million {VECTOR.key.get_reference(phrase="vectors")} takes long. An approximate method finds the same 5 articles, or
nearly the
same, in a fraction of the time.

:::question
Why are approximate variants of nearest neighbor search used?
- A) Exact search is slow for large {COLLECTION.key.get_reference(phrase="collections")} because it compares the query with every {VECTOR.key.get_reference(phrase="vector")}
- B) Exact search is impossible
- C) Approximate search is always exact
- D) {VECTOR.key.get_reference(phrase="Vectors")} cannot be compared
Correct: A
:::
"""


NEAREST_NEIGHBOR_SEARCH = _NearestNeighborSearch(
    key=DefinitionKey(
        name="nearest neighbor search",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("similarity search", "vector search", "nearest neighbour search"),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.embedding import EMBEDDING
from definit_db.data.field.computer_science.nearest_neighbor_search import NEAREST_NEIGHBOR_SEARCH
from definit_db.data.field.computer_science.text_embedding import TEXT_EMBEDDING
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.result import RESULT


class _SemanticSearch(Definition):
    plain_mentions = ("meaning",)

    def _get_content(self) -> str:
        return f"""
Semantic search is a search that finds {RESULT.key.get_reference(phrase="results")} by their meaning instead of by
their exact words. The query and the
content are turned into {TEXT_EMBEDDING.key.get_reference(phrase="text embeddings")}, and a
{NEAREST_NEIGHBOR_SEARCH.key.get_reference(phrase="nearest neighbor search")} returns the
{RESULT.key.get_reference(phrase="results")} whose
{EMBEDDING.key.get_reference(phrase="embeddings")} are closest to the {EMBEDDING.key.get_reference(phrase="embedding")}
of the query. Semantic search finds content that is written with other words than the query, in cases where a search by
exact words would
find nothing.

---

A user searches for `car` in a {COLLECTION.key.get_reference()} of documents. A search by exact words finds only the
documents that contain the word `car`. A semantic search also finds documents about `automobile` or `vehicle`, because
the {EMBEDDING.key.get_reference(phrase="embeddings")} of these words are close to the
{EMBEDDING.key.get_reference(phrase="embedding")} of `car`.

:::question
A query for `car` returns an article about `automobile` even though the exact word is absent. Which option explains what semantic search found?
- A) Nothing
- B) Only exact matches
- C) Only images
- D) Content written with other words than the query but with similar meaning
Correct: D
:::
"""


SEMANTIC_SEARCH = _SemanticSearch(
    key=DefinitionKey(
        name="semantic search",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.retrieval.semantic_search import (
    SEMANTIC_SEARCH,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.list import LIST
from definit_db.data.field.mathematics.definitions.fundamental.merge import MERGE
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT
from definit_db.data.field.mathematics.definitions.notations.term import TERM


class _HybridSearch(Definition):
    plain_mentions = (
        "balances",
        "meaning",
        "numbers",
        "problem",
        "problems",
        "product",
    )

    def _get_content(self) -> str:
        return f"""
Hybrid search is a search that combines a search by exact words with a
{SEMANTIC_SEARCH.key.get_reference(phrase="semantic search")}. The search by exact words finds
{RESULT.key.get_reference(phrase="results")}
that contain the exact {TERM.key.get_reference(phrase="terms")} of the query, such as names or product numbers. The
{SEMANTIC_SEARCH.key.get_reference(phrase="semantic search")} finds {RESULT.key.get_reference(phrase="results")}
with a similar meaning, also when
they use other words. The {RESULT.key.get_reference(phrase="results")} of the two searches are {MERGE.key.get_reference(phrase="merged")} into one
{LIST.key.get_reference()}, usually
with a method that balances the two rankings.

---

A user searches for `iPhone 15 charger not working`. The search by exact words finds documents that contain the product
name `iPhone 15`. The {SEMANTIC_SEARCH.key.get_reference(phrase="semantic search")} finds documents about charging
problems, also those that do not mention this product. Hybrid search returns both kinds of documents, so the user gets
documents for the exact product as well as documents about the same kind of problem.
"""


HYBRID_SEARCH = _HybridSearch(
    key=DefinitionKey(
        name="hybrid search",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

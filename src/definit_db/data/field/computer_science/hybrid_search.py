from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.semantic_search import SEMANTIC_SEARCH
from definit_db.data.field.mathematics.merge import MERGE
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.term import TERM


class _HybridSearch(Definition):
    plain_mentions = (
        "balances",
        "meaning",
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

:::question
One search finds exact product names and another finds articles with similar meaning. Which option describes combining them?
- A) Two text searches
- B) Two databases
- C) A search by exact words with a {SEMANTIC_SEARCH.key.get_reference(phrase="semantic search")}, {MERGE.key.get_reference(phrase="merging")} the {RESULT.key.get_reference(phrase="results")} into one {LIST.key.get_reference(phrase="list")}
- D) Search and comparison only
Correct: C
:::
"""


HYBRID_SEARCH = _HybridSearch(
    key=DefinitionKey(
        name="hybrid search",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

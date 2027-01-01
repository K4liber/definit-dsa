from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.context_retrieval import CONTEXT_RETRIEVAL
from definit_db.data.field.computer_science.context_window import CONTEXT_WINDOW
from definit_db.data.field.computer_science.embedding import EMBEDDING
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.nearest_neighbor_search import NEAREST_NEIGHBOR_SEARCH
from definit_db.data.field.computer_science.semantic_search import SEMANTIC_SEARCH
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.result import RESULT


class _Reranking(Definition):
    plain_mentions = (
        "passed",
        "Passing",
        "process",
    )

    def _get_content(self) -> str:
        return f"""
Reranking is the process of putting a {LIST.key.get_reference()} of retrieved
{RESULT.key.get_reference(phrase="results")} in a new
{ORDER.key.get_reference(phrase="order")} with a more
accurate {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}, so that the most relevant
{RESULT.key.get_reference(phrase="results")} come first. The
first {CONTEXT_RETRIEVAL.key.get_reference(phrase="context retrieval")} uses a fast method that returns many candidates, for example a
{NEAREST_NEIGHBOR_SEARCH.key.get_reference(phrase="nearest neighbor search")} on
{EMBEDDING.key.get_reference(phrase="embeddings")}. A slower and more accurate
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")}, the reranker, then reads each candidate
together with the query and gives it a score for how well it answers the query. The candidates are {ORDER.key.get_reference(phrase="ordered")} by these
scores, and only the best few of them are used.

---

A {SEMANTIC_SEARCH.key.get_reference(phrase="semantic search")} returns 50 help articles for a user question.
Passing all 50 to the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} would fill most of the
{CONTEXT_WINDOW.key.get_reference(phrase="context window")}. A reranker reads the question together with each
article and scores how well each article answers the question. The 3 articles with the highest scores
are passed to the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}.

:::question
A reranker reads the query with each of 50 articles and sends only the top 3 to the next step. Which option describes its task?
- A) It retrieves more candidates
- B) It deletes {RESULT.key.get_reference(phrase="results")}
- C) It {TRAINING.key.get_reference(phrase="trains")} the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
- D) It reads each candidate together with the query and changes the {ORDER.key.get_reference(phrase="order")} of the {RESULT.key.get_reference(phrase="results")} so the most relevant come first
Correct: D
:::
"""


RERANKING = _Reranking(
    key=DefinitionKey(
        name="reranking",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("re-ranking", "reranker"),
)

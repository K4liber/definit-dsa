from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.chunking import CHUNKING
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.context_window import CONTEXT_WINDOW
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.knowledge_base import KNOWLEDGE_BASE
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.semantic_search import SEMANTIC_SEARCH
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.result import RESULT


class _ContextRetrieval(Definition):
    plain_mentions = ("passed",)

    def _get_content(self) -> str:
        return f"""
Context retrieval is the step of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} system that finds the pieces of {DATA.key.get_reference()} that
are relevant to a query and gives them to the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} in its {CONTEXT.key.get_reference()}, for example with a
{SEMANTIC_SEARCH.key.get_reference(phrase="semantic search")} over a
{KNOWLEDGE_BASE.key.get_reference(phrase="knowledge base")}. The {RESULT.key.get_reference(phrase="result")} of the
context retrieval is a
{LIST.key.get_reference()} of pieces, usually ranked by relevance, and only the first few of them are
used.

---

A user asks `What is the return policy for shoes?`. The context retrieval compares the question with 100,000
{CHUNKING.key.get_reference(phrase="chunks")} of the documents of the company and returns the 5
{CHUNKING.key.get_reference(phrase="chunks")} that deal with returns. Only these 5
{CHUNKING.key.get_reference(phrase="chunks")} are passed to the
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}, not the whole
{COLLECTION.key.get_reference(phrase="collection")} of documents.

:::question
In this example, what is the {RESULT.key.get_reference(phrase="result")} of context retrieval?
- A) A new {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
- B) A longer {CONTEXT_WINDOW.key.get_reference(phrase="context window")}
- C) A {LIST.key.get_reference(phrase="list")} of pieces relevant to the query, usually ranked by relevance, of which only the first few are used
- D) A {TRAINING.key.get_reference(phrase="trained")} judge
Correct: C
:::
"""


CONTEXT_RETRIEVAL = _ContextRetrieval(
    key=DefinitionKey(
        name="context retrieval",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

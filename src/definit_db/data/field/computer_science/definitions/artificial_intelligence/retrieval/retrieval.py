from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.retrieval.chunking import CHUNKING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.retrieval.knowledge_base import (
    KNOWLEDGE_BASE,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.retrieval.semantic_search import (
    SEMANTIC_SEARCH,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.list import LIST
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.mathematics.definitions.fundamental.collection import COLLECTION
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT


class _Retrieval(Definition):
    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
Retrieval is the process of finding the pieces of {DATA.key.get_reference()} that are relevant to a
query and returning them from a larger {COLLECTION.key.get_reference()}. In a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} system, retrieval selects the content that
is given to the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} in its {CONTEXT.key.get_reference()}, for
example with a
{SEMANTIC_SEARCH.key.get_reference(phrase="semantic search")} over a
{KNOWLEDGE_BASE.key.get_reference(phrase="knowledge base")}. The {RESULT.key.get_reference(phrase="result")} of the
retrieval is a
{LIST.key.get_reference()} of pieces, usually ranked by relevance, and only the first few of them are
used.

---

A user asks `What is the return policy for shoes?`. The retrieval compares the question with 100,000
{CHUNKING.key.get_reference(phrase="chunks")} of the documents of the company and returns the 5
{CHUNKING.key.get_reference(phrase="chunks")} that deal with returns. Only these 5
{CHUNKING.key.get_reference(phrase="chunks")} are passed to the
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}, not the whole
{COLLECTION.key.get_reference(phrase="collection")} of documents.
"""


RETRIEVAL = _Retrieval(
    key=DefinitionKey(
        name="retrieval",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("information retrieval",),
)

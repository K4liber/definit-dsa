from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.chunking import CHUNKING
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.text_embedding import TEXT_EMBEDDING
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.computer_science.vector_database import VECTOR_DATABASE
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.information import INFORMATION


class _KnowledgeBase(Definition):
    plain_mentions = ("product",)

    def _get_content(self) -> str:
        return f"""
A knowledge base is a {COLLECTION.key.get_reference()} of {INFORMATION.key.get_reference()} that is
prepared to be used by a system that answers questions: documents, articles, manuals, or entries in
the form of questions and answers. A knowledge base for a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} system is usually prepared with
{CHUNKING.key.get_reference()}. The {CHUNKING.key.get_reference(phrase="chunks")} are turned into
{TEXT_EMBEDDING.key.get_reference(phrase="text embeddings")} and {STORAGE.key.get_reference(phrase="stored")} in a
{VECTOR_DATABASE.key.get_reference(phrase="vector database")}, so that the part of the knowledge base
that is relevant to a question can be found.

---

A company builds a knowledge base from its internal documents: the employee handbook, the product
manuals, and past support tickets. When an employee asks `How many vacation days do I get?`, the
system finds the paragraph of the handbook that answers the question and gives this paragraph to the
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}.

:::question
How is a knowledge base for a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} system usually prepared?
- A) By hand only
- B) By {TRAINING.key.get_reference(phrase="training")} a new {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
- C) With {CHUNKING.key.get_reference(phrase="chunking")}: {CHUNKING.key.get_reference(phrase="chunks")} are turned into {TEXT_EMBEDDING.key.get_reference(phrase="text embeddings")} and {STORAGE.key.get_reference(phrase="stored")} in a {VECTOR_DATABASE.key.get_reference(phrase="vector database")}
- D) By deleting documents
Correct: C
:::
"""


KNOWLEDGE_BASE = _KnowledgeBase(
    key=DefinitionKey(
        name="knowledge base",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

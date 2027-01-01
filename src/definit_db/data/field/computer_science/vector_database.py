from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.embedding import EMBEDDING
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.nearest_neighbor_search import NEAREST_NEIGHBOR_SEARCH
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.text_embedding import TEXT_EMBEDDING
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.vector import VECTOR


class _VectorDatabase(Definition):
    forms = ("vector databases",)

    plain_mentions = ("address", "meaning",)

    def _get_content(self) -> str:
        return f"""
A vector database is a database that {STORAGE.key.get_reference(phrase="stores")} {VECTOR.key.get_reference(phrase="vectors")} together with
other {DATA.key.get_reference(phrase="data")} and is built for
{NEAREST_NEIGHBOR_SEARCH.key.get_reference(phrase="nearest neighbor search")}. It uses special
{DATA_STRUCTURE.key.get_reference(phrase="data structures")}, so that the closest
{VECTOR.key.get_reference(phrase="vectors")} are found without comparing the query with every
{STORAGE.key.get_reference(phrase="stored")} {VECTOR.key.get_reference(phrase="vector")}. It can also filter the
{VECTOR.key.get_reference(phrase="vectors")} by other {DATA.key.get_reference(phrase="data")} that is
{STORAGE.key.get_reference(phrase="stored")} with
them, such as a date or a category, before the search. Vector databases are used to {STORAGE.key.get_reference(phrase="store")}
{TEXT_EMBEDDING.key.get_reference(phrase="text embeddings")} and to search them by meaning.

---

An {APPLICATION.key.get_reference(phrase="application")} {STORAGE.key.get_reference(phrase="stores")} 2 million
help articles. For each article, it {COMPUTATION.key.get_reference(phrase="computes")} the
{TEXT_EMBEDDING.key.get_reference(phrase="text embedding")} and {STORAGE.key.get_reference(phrase="stores")} the
{EMBEDDING.key.get_reference(phrase="embedding")} together with the title and the
address of the article in a vector database. When a user asks a question, the
{APPLICATION.key.get_reference(phrase="application")} sends the
{EMBEDDING.key.get_reference(phrase="embedding")} of the
question to the database and gets back the 5 most similar articles in a few milliseconds.

:::question
An {APPLICATION.key.get_reference(phrase="application")} needs the closest article {VECTOR.key.get_reference(phrase="vectors")} without comparing the query with all 2 million {VECTOR.key.get_reference(phrase="vectors")}. Which option identifies what a vector database is built for?
- A) {NEAREST_NEIGHBOR_SEARCH.key.get_reference(phrase="Nearest neighbor search")}: finding the closest {VECTOR.key.get_reference(phrase="vectors")} without comparing the query with every {STORAGE.key.get_reference(phrase="stored")} {VECTOR.key.get_reference(phrase="vector")}
- B) Comparing every {VECTOR.key.get_reference(phrase="vector")} with every other {VECTOR.key.get_reference(phrase="vector")}
- C) {STORAGE.key.get_reference(phrase="Storing")} text only
- D) {TRAINING.key.get_reference(phrase="Training")} {MACHINE_LEARNING_MODEL.key.get_reference(phrase="models")}
Correct: A
:::
"""


VECTOR_DATABASE = _VectorDatabase(
    key=DefinitionKey(
        name="vector database",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("vector store", "vector DB"),
)

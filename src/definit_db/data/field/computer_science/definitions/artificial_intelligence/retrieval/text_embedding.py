from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.embedding import (
    EMBEDDING,
)
from definit_db.data.field.mathematics.definitions.fundamental.vector import VECTOR


class _TextEmbedding(Definition):
    plain_mentions = (
        "mean",
        "meaning",
    )

    def _get_content(self) -> str:
        return f"""
A text embedding is an {EMBEDDING.key.get_reference()} of a whole piece of text, such as a sentence, a
paragraph, or a document. It is produced by a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} that was {TRAINING.key.get_reference(phrase="trained")} to turn
texts into {VECTOR.key.get_reference(phrase="vectors")} in such a way that texts with a similar meaning
get text embeddings that are close to each other. Comparing text embeddings finds texts with a similar
meaning, also when they do not share a single word.

---

The sentences `How do I reset my password?` and `I forgot my login credentials` share only the word
`I`, but their text embeddings are close to each other, because the sentences mean nearly the same. A
search with the first sentence therefore finds a help article that is written with the words of the
second one.
"""


TEXT_EMBEDDING = _TextEmbedding(
    key=DefinitionKey(
        name="text embedding",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("text embeddings", "sentence embedding"),
)

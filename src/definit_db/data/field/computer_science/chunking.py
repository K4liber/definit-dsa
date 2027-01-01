from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.context_window import CONTEXT_WINDOW
from definit_db.data.field.computer_science.embedding import EMBEDDING
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.text_embedding import TEXT_EMBEDDING
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.term import TERM


class _Chunking(Definition):
    forms = ("chunk", "chunks")

    plain_mentions = (
        "called",
        "meaning",
        "process",
        "setting",
    )

    def _get_content(self) -> str:
        return f"""
Chunking is the process of splitting long texts into smaller pieces, called chunks, before the
pieces are turned into {TEXT_EMBEDDING.key.get_reference(phrase="text embeddings")} and {STORAGE.key.get_reference(phrase="stored")}. Chunking
is needed because a {TEXT_EMBEDDING.key.get_reference(phrase="text embedding")} represents a short text
better than a long one, and because a text has to fit in the
{CONTEXT_WINDOW.key.get_reference(phrase="context window")} of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}. Chunks are often described by a
number of {TOKEN.key.get_reference(phrase="tokens")}. The way a text is
split, by a fixed length, by paragraphs, or by meaning, has a large influence on what a search finds later.

---

A manual of 50 pages cannot be used as one piece. An {EMBEDDING.key.get_reference(phrase="embedding")} of the whole
manual would describe it only in general
{TERM.key.get_reference(phrase="terms")}. The manual is split into chunks of about 300
{TOKEN.key.get_reference(phrase="tokens")}, one for each paragraph
or section. When a user asks about a specific setting, only the chunk that describes this setting is
found and given to the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}.

:::question
Why is chunking needed before {STORAGE.key.get_reference(phrase="storing")} {TEXT_EMBEDDING.key.get_reference(phrase="text embeddings")}?
- A) Because a {TEXT_EMBEDDING.key.get_reference(phrase="text embedding")} represents a short text better than a long one, and a text has to fit in the {CONTEXT_WINDOW.key.get_reference(phrase="context window")}
- B) Because long texts are illegal
- C) Because {EMBEDDING.key.get_reference(phrase="embeddings")} cost nothing
- D) Because {MACHINE_LEARNING_MODEL.key.get_reference(phrase="models")} dislike documents
Correct: A
:::
"""


CHUNKING = _Chunking(
    key=DefinitionKey(
        name="chunking",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("text chunking", "text splitting"),
)

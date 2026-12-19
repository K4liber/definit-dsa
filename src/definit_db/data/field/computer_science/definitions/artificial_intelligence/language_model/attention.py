from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.embedding import (
    EMBEDDING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN


class _Attention(Definition):
    def _get_content(self) -> str:
        return f"""
Attention is a mechanism that lets a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} decide, for each
{TOKEN.key.get_reference()}, which other
{TOKEN.key.get_reference(phrase="tokens")} in the {CONTEXT.key.get_reference()} are relevant to it. The
{EMBEDDING.key.get_reference()} of the {TOKEN.key.get_reference(phrase="token")} is compared with the
{EMBEDDING.key.get_reference(phrase="embeddings")} of all the other {TOKEN.key.get_reference(phrase="tokens")}, the
comparisons are turned into positive scores that add up to 1 (the attention weights), and the new representation of the
{TOKEN.key.get_reference(phrase="token")} is a weighted average of all the
{EMBEDDING.key.get_reference(phrase="embeddings")}, computed with these weights.
{TOKEN.key.get_reference(phrase="Tokens")} that are relevant to the {TOKEN.key.get_reference(phrase="token")} get high
weights and influence it strongly;
the others hardly influence it at all.

---

In the sentence `The cat sat on the mat because it was tired`, the {TOKEN.key.get_reference(phrase="token")} `it` is
related to `cat`. When `it` is processed, attention assigns a high weight to `cat` and low weights to
{TOKEN.key.get_reference(phrase="tokens")} such as `the`. The new representation of `it` is therefore dominated by the
meaning of `cat`, which helps the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} to resolve what
`it` refers to.
"""


ATTENTION = _Attention(
    key=DefinitionKey(
        name="attention",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("self-attention", "attention mechanism"),
)

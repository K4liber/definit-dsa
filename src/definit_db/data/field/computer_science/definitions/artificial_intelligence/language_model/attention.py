from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.embedding import (
    EMBEDDING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN


class _Attention(Definition):
    def _get_content(self) -> str:
        return f"""
Attention is a mechanism that lets a model decide, for each {TOKEN.key.get_reference()}, which other tokens in
the {CONTEXT.key.get_reference()} are relevant to it. The {EMBEDDING.key.get_reference()} of the token is compared
with the embeddings of all the other tokens, the comparisons are turned into positive scores that add up to 1
(the attention weights), and the new representation of the token is a weighted average of all the embeddings,
computed with these weights. Tokens that are relevant to the token get high weights and influence it strongly;
the others hardly influence it at all.

---

In the sentence `The cat sat on the mat because it was tired`, the token `it` is related to `cat`. When `it`
is processed, attention assigns a high weight to `cat` and low weights to tokens such as `the`. The new
representation of `it` is therefore dominated by the meaning of `cat`, which helps the model to resolve what
`it` refers to.
"""


ATTENTION = _Attention(
    key=DefinitionKey(
        name="attention",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("self-attention", "attention mechanism"),
)

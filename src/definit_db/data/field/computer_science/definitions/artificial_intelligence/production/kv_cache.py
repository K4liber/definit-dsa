from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.attention import (
    ATTENTION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.completion import COMPLETION
from definit_db.data.field.computer_science.definitions.fundamental.cache import CACHE
from definit_db.data.field.computer_science.definitions.fundamental.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER


class _KvCache(Definition):
    def _get_content(self) -> str:
        return f"""
KV cache is a {CACHE.key.get_reference()} that a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} keeps while it produces a
{COMPLETION.key.get_reference()}. For every {TOKEN.key.get_reference()} of the {CONTEXT.key.get_reference()}, the
{ATTENTION.key.get_reference()} mechanism of the model needs two intermediate results, which are called the
key and the value of the token. The KV cache stores them, so that they do not have to be computed
again for each new token. Without the KV cache, every new token would require processing the whole
context again. The cache needs a lot of {COMPUTER_MEMORY.key.get_reference(phrase="memory")}, and it grows
with the {NUMBER.key.get_reference(phrase="number")} of tokens in the context.

---

A model has produced 500 tokens of a completion. For the 501st token, the attention mechanism needs
the keys and values of all 500 tokens of the context. With the KV cache, they are read from the cache,
and only the last token has to be processed. Without the cache, all 501 tokens would have to be
processed again for every new token.
"""


KV_CACHE = _KvCache(
    key=DefinitionKey(
        name="KV cache",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("key-value cache",),
)

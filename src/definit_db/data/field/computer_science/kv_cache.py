from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.attention import ATTENTION
from definit_db.data.field.computer_science.cache import CACHE
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.result import RESULT


class _KvCache(Definition):
    plain_mentions = (
        "called",
        "key",
        "keys",
        "processed",
        "processing",
    )

    def _get_content(self) -> str:
        return f"""
KV cache is a {CACHE.key.get_reference()} that a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} keeps while
it produces a {COMPLETION.key.get_reference()}. For every {TOKEN.key.get_reference()} of the
{CONTEXT.key.get_reference()}, the {ATTENTION.key.get_reference()} mechanism of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} needs two intermediate
{RESULT.key.get_reference(phrase="results")}, which are called the key and the value of the
{TOKEN.key.get_reference(phrase="token")}. The KV cache {STORAGE.key.get_reference(phrase="stores")}
them, so that they do not have to be {COMPUTATION.key.get_reference(phrase="computed")} again for each new {TOKEN.key.get_reference(phrase="token")}. Without the
KV cache, every new {TOKEN.key.get_reference(phrase="token")} would require processing the whole
{CONTEXT.key.get_reference(phrase="context")} again. The {CACHE.key.get_reference(phrase="cache")} needs a lot of
{COMPUTER_MEMORY.key.get_reference(phrase="memory")}, and it grows with the number
of {TOKEN.key.get_reference(phrase="tokens")} in the {CONTEXT.key.get_reference(phrase="context")}.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} has produced 500
{TOKEN.key.get_reference(phrase="tokens")} of a
{COMPLETION.key.get_reference(phrase="completion")}. For the 501st {TOKEN.key.get_reference(phrase="token")}, the
{ATTENTION.key.get_reference(phrase="attention mechanism")} needs the keys and values of all 500
{TOKEN.key.get_reference(phrase="tokens")} of the {CONTEXT.key.get_reference(phrase="context")}. With the KV cache, they
are read from the {CACHE.key.get_reference(phrase="cache")}, and only the last {TOKEN.key.get_reference(phrase="token")}
has to be processed. Without the {CACHE.key.get_reference(phrase="cache")}, all 501
{TOKEN.key.get_reference(phrase="tokens")} would have to be processed again for every new
{TOKEN.key.get_reference(phrase="token")}.

:::question
For {TOKEN.key.get_reference(phrase="token")} 501, earlier {ATTENTION.key.get_reference(phrase="attention")} {RESULT.key.get_reference(phrase="results")} are read from the KV cache. Which option describes what it {STORAGE.key.get_reference(phrase="stores")}?
- A) The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}'s size
- B) The letters
- C) The key and value intermediate {RESULT.key.get_reference(phrase="results")} of {ATTENTION.key.get_reference(phrase="attention")} for every {TOKEN.key.get_reference(phrase="token")} of the {CONTEXT.key.get_reference(phrase="context")}, so they are not {COMPUTATION.key.get_reference(phrase="recomputed")} for each new {TOKEN.key.get_reference(phrase="token")}
- D) The {PROMPT.key.get_reference(phrase="prompts")}
Correct: C
:::
"""


KV_CACHE = _KvCache(
    key=DefinitionKey(
        name="KV cache",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("key-value cache",),
)

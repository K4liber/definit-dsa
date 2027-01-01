from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.cache import CACHE
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.system_prompt import SYSTEM_PROMPT
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.result import RESULT


class _PromptCaching(Definition):
    plain_mentions = (
        "process",
        "processed",
        "processing",
    )

    def _get_content(self) -> str:
        return f"""
Prompt caching is a technique in which the {RESULT.key.get_reference(phrase="result")} of processing a
{PROMPT.key.get_reference(phrase="prompt")}, or of the
part of it that is the same in many requests, is kept in a {CACHE.key.get_reference()} and used again for later
requests. The repeated part does not have to be processed again, so the later requests can be faster and cheaper. Prompt
caching works when a provider supports it and the beginning is exactly the same across requests. This is
why the parts that change are placed at the end of the {PROMPT.key.get_reference(phrase="prompt")}. Sometimes a provider charges less for the {TOKEN.key.get_reference(phrase="tokens")} that are found in the {CACHE.key.get_reference(phrase="cache")}.

---

An {APPLICATION.key.get_reference(phrase="application")} sends 1,000 requests per hour. All of them start with the same
{SYSTEM_PROMPT.key.get_reference(phrase="system prompt")} of 2,000 {TOKEN.key.get_reference(phrase="tokens")}, and they
end with a different user question. With prompt caching, the {SYSTEM_PROMPT.key.get_reference(phrase="system prompt")}
is processed once, and the {RESULT.key.get_reference(phrase="result")} is reused for the next requests. Each request
only has to process its own question,
which makes the requests faster
and cheaper.

:::question
Two requests start with an identical 2,000-{TOKEN.key.get_reference(phrase="token")} {SYSTEM_PROMPT.key.get_reference(phrase="system prompt")} but end with different questions. Which option describes when the same work can be used again?
- A) Always
- B) Only for short {PROMPT.key.get_reference(phrase="prompts")}
- C) Only for images
- D) When the provider supports this technique and the shared beginning of the {PROMPT.key.get_reference(phrase="prompts")} is exactly the same
Correct: D
:::
"""


PROMPT_CACHING = _PromptCaching(
    key=DefinitionKey(
        name="prompt caching",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("prompt cache",),
)

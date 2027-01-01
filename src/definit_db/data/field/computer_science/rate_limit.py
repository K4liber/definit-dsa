from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.model_provider import MODEL_PROVIDER
from definit_db.data.field.computer_science.token import TOKEN


class _RateLimit(Definition):
    forms = ("rate limits",)

    plain_mentions = (
        "limit",
        "processed",
    )

    def _get_content(self) -> str:
        return f"""
A rate limit is a restriction on how often or how much a service may be used in a given time, for example a
number of requests per minute or a number of
{TOKEN.key.get_reference(phrase="tokens")} per minute. A {MODEL_PROVIDER.key.get_reference(phrase="model provider")}
uses rate limits to share its capacity between all of its users. An
{APPLICATION.key.get_reference(phrase="application")} that goes over the limit receives an
error for the requests above the limit. It has to wait and repeat these requests later, usually after a delay that grows
with every failed attempt.

---

A provider allows 100 requests and 60,000 {TOKEN.key.get_reference(phrase="tokens")} per minute for one account. An
{APPLICATION.key.get_reference(phrase="application")} sends 500 requests in one minute. The first 100 requests
are processed. The other 400 receive an error. The
{APPLICATION.key.get_reference(phrase="application")} waits for the next minute and repeats them, with a longer
delay after each new error,
until all of them are processed.

:::question
An account allows 100 requests per minute, and an {APPLICATION.key.get_reference(phrase="application")} sends 120. What happens to the last 20?
- A) It receives an error for the requests above the limit and has to wait and repeat them later
- B) Nothing
- C) The provider adds capacity instantly
- D) The account is deleted
Correct: A
:::
"""


RATE_LIMIT = _RateLimit(
    key=DefinitionKey(
        name="rate limit",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("rate limiting", "API rate limit"),
)

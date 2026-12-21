from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.sampling import SAMPLING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.top_k_sampling import (
    TOP_K_SAMPLING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.probability import PROBABILITY


class _TopPSampling(Definition):
    plain_mentions = (
        "called",
        "p",
        "scaled",
    )

    def _get_content(self) -> str:
        return f"""
Top-p sampling (also called nucleus sampling) is a {SAMPLING.key.get_reference()} rule in which only the smallest group
of most probable {TOKEN.key.get_reference(phrase="tokens")} whose
{PROBABILITY.key.get_reference(phrase="probabilities")} add up to at least p can be selected. Unlike
{TOP_K_SAMPLING.key.get_reference(phrase="top-k sampling")}, the
{NUMBER.key.get_reference(phrase="number")} of {TOKEN.key.get_reference(phrase="tokens")} that are kept changes from
step to step: when one
{TOKEN.key.get_reference(phrase="token")} is clearly the most likely, the group is small, and when the
{PROBABILITY.key.get_reference(phrase="probability")} is spread over many {TOKEN.key.get_reference(phrase="tokens")},
the group is large. The {PROBABILITY.key.get_reference(phrase="probabilities")} of the kept
{TOKEN.key.get_reference(phrase="tokens")} are scaled up so that they add up to 1 again.

---

With the {PROBABILITY.key.get_reference(phrase="probabilities")} ` Paris` = 0.6, ` a` = 0.1, ` not` = 0.05
and ` banana` = 0.001, top-p sampling with p = 0.7 keeps ` Paris` and ` a`, because together they reach 0.7. Their
{PROBABILITY.key.get_reference(phrase="probabilities")} are scaled to about 0.86 and 0.14. At a step where the most
probable {TOKEN.key.get_reference(phrase="token")} already has
{PROBABILITY.key.get_reference(phrase="probability")} 0.9, the same value p = 0.7 keeps this
{TOKEN.key.get_reference(phrase="token")} alone.
"""


TOP_P_SAMPLING = _TopPSampling(
    key=DefinitionKey(
        name="top-p sampling",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("nucleus sampling", "top-p"),
)

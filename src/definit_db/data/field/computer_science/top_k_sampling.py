from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.sampling import SAMPLING
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.probability import PROBABILITY


class _TopKSampling(Definition):
    plain_mentions = (
        "leaves",
        "scaled",
    )

    def _get_content(self) -> str:
        return f"""
Top-k sampling is a {SAMPLING.key.get_reference()} rule in which only the k most probable
{TOKEN.key.get_reference(phrase="tokens")} can be selected. At each step, all the other
{TOKEN.key.get_reference(phrase="tokens")} are discarded, and the
{PROBABILITY.key.get_reference(phrase="probabilities")} of the remaining k {TOKEN.key.get_reference(phrase="tokens")}
are scaled up so that they add up to 1 again. A small k makes the {OUTPUT.key.get_reference(phrase="output")} safer
and more focused, because only the most
likely {TOKEN.key.get_reference(phrase="tokens")} can appear in it; a large k leaves more room for variety.

---

With the {PROBABILITY.key.get_reference(phrase="probabilities")} ` Paris` = 0.6, ` a` = 0.1, ` not` = 0.05
and ` banana` = 0.001, top-k sampling with k = 2 keeps only ` Paris` and ` a`. Their
{PROBABILITY.key.get_reference(phrase="probabilities")} are scaled to 0.6 / 0.7, which is about 0.86, and 0.1 / 0.7,
which is about 0.14. ` Paris` is still the most likely choice, and ` banana` can never be selected.

:::question
Using the same {PROBABILITY.key.get_reference(phrase="probabilities")}, what is the scaled {PROBABILITY.key.get_reference(phrase="probability")} of ` Paris` when top-k sampling uses k = 3?
- A) 0.6
- B) 0.75
- C) 0.8
- D) 0.86
Correct: C
:::
"""


TOP_K_SAMPLING = _TopKSampling(
    key=DefinitionKey(
        name="top-k sampling",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("top-k",),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.decoding import DECODING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.mathematics.definitions.fundamental.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.definitions.fundamental.randomness import RANDOMNESS


class _Sampling(Definition):
    def _get_content(self) -> str:
        return f"""
Sampling is a {DECODING.key.get_reference()} rule that selects the next {TOKEN.key.get_reference()} at random according
to the {DISTRIBUTION.key.get_reference()} of the model: a {TOKEN.key.get_reference(phrase="token")} with probability 0.3
is selected in about 3 runs out of 10. Because of this {RANDOMNESS.key.get_reference()}, the same prompt can lead to
different outputs, and less likely {TOKEN.key.get_reference(phrase="tokens")} are sometimes selected, which makes the
output more varied.

---

With the probabilities ` Paris` = 0.6, ` a` = 0.1 and ` not` = 0.05, sampling selects ` Paris` most of the time, but
about one run in ten gives ` a`. Running the same prompt several times therefore leads to different continuations,
whereas always taking the most probable {TOKEN.key.get_reference(phrase="token")} would give the same continuation each
time.
"""


SAMPLING = _Sampling(
    key=DefinitionKey(
        name="sampling",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("random sampling", "stochastic decoding"),
)

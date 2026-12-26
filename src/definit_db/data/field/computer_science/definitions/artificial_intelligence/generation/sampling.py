from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.decoding import DECODING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.mathematics.definitions.fundamental.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.fundamental.probability import PROBABILITY
from definit_db.data.field.mathematics.definitions.fundamental.randomness import RANDOMNESS


class _Sampling(Definition):
    def _get_content(self) -> str:
        return f"""
Sampling is a {DECODING.key.get_reference()} rule that selects the next {TOKEN.key.get_reference()} at
{RANDOMNESS.key.get_reference(phrase="random")} according
to the {DISTRIBUTION.key.get_reference()} of the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}: a
{TOKEN.key.get_reference(phrase="token")} with {PROBABILITY.key.get_reference(phrase="probability")} 0.3
is selected in about 3 runs out of 10. Because of this {RANDOMNESS.key.get_reference()}, the same
{PROMPT.key.get_reference(phrase="prompt")} can lead to
different {OUTPUT.key.get_reference(phrase="outputs")}, and less likely {TOKEN.key.get_reference(phrase="tokens")}
are sometimes selected, which makes the
{OUTPUT.key.get_reference(phrase="output")} more varied.

---

With the {PROBABILITY.key.get_reference(phrase="probabilities")} ` Paris` = 0.6, ` a` = 0.1 and ` not` = 0.05,
sampling selects ` Paris` most of the time, but
about one run in ten gives ` a`. Running the same {PROMPT.key.get_reference(phrase="prompt")} several times
therefore leads to different continuations,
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

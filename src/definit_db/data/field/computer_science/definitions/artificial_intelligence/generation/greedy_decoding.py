from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.decoding import DECODING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.greedy_algorithm import GREEDY_ALGORITHM
from definit_db.data.field.mathematics.definitions.fundamental.determinism import DETERMINISM
from definit_db.data.field.mathematics.definitions.fundamental.probability import PROBABILITY


class _GreedyDecoding(Definition):
    def _get_content(self) -> str:
        return f"""
Greedy decoding is a {DECODING.key.get_reference()} rule that selects, at every step, the {TOKEN.key.get_reference()}
with the highest {PROBABILITY.key.get_reference()}. Like a
{GREEDY_ALGORITHM.key.get_reference(phrase="greedy algorithm")}, it builds the output piece by piece and always takes
the option with the most immediate benefit. A less likely {TOKEN.key.get_reference(phrase="token")} is never selected,
so the output is fully determined by the model and the context: greedy decoding is
{DETERMINISM.key.get_reference(phrase="deterministic")}, and the same prompt always leads to the same completion. Greedy
decoding can get stuck in a poor continuation, because the most probable {TOKEN.key.get_reference(phrase="token")} at
one step does not guarantee the best text as a whole.

---

With the {PROBABILITY.key.get_reference(phrase="probabilities")} ` Paris` = 0.6, ` a` = 0.1 and ` not` = 0.05, greedy
decoding selects ` Paris`. Repeating the same request always gives ` Paris`, and the less likely
{TOKEN.key.get_reference(phrase="tokens")} can never be selected, although one of them might have
led to a better text.
"""


GREEDY_DECODING = _GreedyDecoding(
    key=DefinitionKey(
        name="greedy decoding",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("greedy search",),
)

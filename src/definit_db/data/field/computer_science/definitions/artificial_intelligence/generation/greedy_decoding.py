from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.decoding import DECODING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.completion import COMPLETION
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.greedy_algorithm import GREEDY_ALGORITHM
from definit_db.data.field.mathematics.definitions.fundamental.determinism import DETERMINISM
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.fundamental.probability import PROBABILITY


class _GreedyDecoding(Definition):
    def _get_content(self) -> str:
        return f"""
Greedy decoding is a {DECODING.key.get_reference()} rule that selects, at every step, the {TOKEN.key.get_reference()}
with the highest {PROBABILITY.key.get_reference()}. Like a
{GREEDY_ALGORITHM.key.get_reference(phrase="greedy algorithm")}, it builds the
{OUTPUT.key.get_reference(phrase="output")} piece by piece and always takes
the option with the most immediate benefit. A less likely {TOKEN.key.get_reference(phrase="token")} is never selected,
so the {OUTPUT.key.get_reference(phrase="output")} is fully determined by the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} and the {CONTEXT.key.get_reference(phrase="context")}:
greedy decoding is
{DETERMINISM.key.get_reference(phrase="deterministic")}, and the same {PROMPT.key.get_reference(phrase="prompt")}
always leads to the same {COMPLETION.key.get_reference(phrase="completion")}. Greedy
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

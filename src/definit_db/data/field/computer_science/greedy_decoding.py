from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.decoding import DECODING
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.determinism import DETERMINISM
from definit_db.data.field.mathematics.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.greedy_algorithm import GREEDY_ALGORITHM
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.probability import PROBABILITY
from definit_db.data.field.mathematics.randomness import RANDOMNESS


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

:::question
Why is greedy decoding {DETERMINISM.key.get_reference(phrase="deterministic")}?
- A) It uses {RANDOMNESS.key.get_reference(phrase="randomness")}
- B) It chooses using a {DISTRIBUTION.key.get_reference(phrase="distribution")}
- C) The font size
- D) It always selects the {TOKEN.key.get_reference(phrase="token")} with the highest {PROBABILITY.key.get_reference(phrase="probability")}, so the same {PROMPT.key.get_reference(phrase="prompt")} always leads to the same {OUTPUT.key.get_reference(phrase="output")}
Correct: D
:::
"""


GREEDY_DECODING = _GreedyDecoding(
    key=DefinitionKey(
        name="greedy decoding",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("greedy search",),
)

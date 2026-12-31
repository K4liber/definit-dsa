from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.next_token_prediction import (
    NEXT_TOKEN_PREDICTION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.vocabulary import (
    VOCABULARY,
)
from definit_db.data.field.mathematics.definitions.fundamental.condition import CONDITION
from definit_db.data.field.mathematics.definitions.fundamental.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.fundamental.probability import PROBABILITY
from definit_db.data.field.mathematics.definitions.fundamental.randomness import RANDOMNESS


class _Decoding(Definition):
    forms = ("decoded",)
    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
Decoding is the process of choosing the {OUTPUT.key.get_reference(phrase="output")}
{TOKEN.key.get_reference(phrase="tokens")} of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} one at a time. At each step, the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} performs
{NEXT_TOKEN_PREDICTION.key.get_reference(phrase="next-token prediction")} and returns a
{DISTRIBUTION.key.get_reference()} over the {VOCABULARY.key.get_reference()}, and a decoding rule decides which
{TOKEN.key.get_reference(phrase="token")} is actually selected: the most probable one, or one drawn at
{RANDOMNESS.key.get_reference(phrase="random")}. The
selected {TOKEN.key.get_reference(phrase="token")} is added to the {CONTEXT.key.get_reference()}, and the step is
repeated until a stopping {CONDITION.key.get_reference(phrase="condition")} is met.

---

After the {CONTEXT.key.get_reference(phrase="context")} `The capital of France is`, the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} returns a
{DISTRIBUTION.key.get_reference(phrase="distribution")} in which ` Paris` has
{PROBABILITY.key.get_reference(phrase="probability")} 0.6 and ` a` has
{PROBABILITY.key.get_reference(phrase="probability")} 0.1. One decoding rule always selects ` Paris`, the most
probable {TOKEN.key.get_reference(phrase="token")};
another rule may occasionally select a different {TOKEN.key.get_reference(phrase="token")}. After the
selection, ` Paris` is part of the {CONTEXT.key.get_reference(phrase="context")}, and the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} predicts the
{TOKEN.key.get_reference(phrase="token")} that follows it.
"""


DECODING = _Decoding(
    key=DefinitionKey(
        name="decoding",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("decoding strategy", "decoding method"),
)

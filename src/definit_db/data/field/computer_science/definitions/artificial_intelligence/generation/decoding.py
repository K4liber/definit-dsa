from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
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
from definit_db.data.field.mathematics.definitions.fundamental.distribution import DISTRIBUTION


class _Decoding(Definition):
    def _get_content(self) -> str:
        return f"""
Decoding is the process of choosing the output {TOKEN.key.get_reference(phrase="tokens")} of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} one at a time. At each step, the model performs
{NEXT_TOKEN_PREDICTION.key.get_reference(phrase="next-token prediction")} and returns a
{DISTRIBUTION.key.get_reference()} over the {VOCABULARY.key.get_reference()}, and a decoding rule decides which
{TOKEN.key.get_reference(phrase="token")} is actually selected: the most probable one, or one drawn at random. The
selected {TOKEN.key.get_reference(phrase="token")} is added to the {CONTEXT.key.get_reference()}, and the step is
repeated until a stopping condition is met.

---

After the {CONTEXT.key.get_reference(phrase="context")} `The capital of France is`, the model returns a
{DISTRIBUTION.key.get_reference(phrase="distribution")} in which ` Paris` has probability 0.6 and ` a` has
probability 0.1. One decoding rule always selects ` Paris`, the most probable {TOKEN.key.get_reference(phrase="token")};
another rule may occasionally select a different {TOKEN.key.get_reference(phrase="token")}. After the
selection, ` Paris` is part of the {CONTEXT.key.get_reference(phrase="context")}, and the model predicts the
{TOKEN.key.get_reference(phrase="token")} that follows it.
"""


DECODING = _Decoding(
    key=DefinitionKey(
        name="decoding",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("decoding strategy", "decoding method"),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.neural_network import (
    NEURAL_NETWORK,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.attention import (
    ATTENTION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _Transformer(Definition):
    def _get_content(self) -> str:
        return f"""
A transformer is a {NEURAL_NETWORK.key.get_reference(phrase="neural network")} architecture that processes a
{SEQUENCE.key.get_reference()} of {TOKEN.key.get_reference(phrase="tokens")} using {ATTENTION.key.get_reference()} as
its main mechanism. In each layer, every token is related directly to every other token of the sequence, so the tokens
are processed in parallel, and a relationship between distant tokens is captured in a single layer. Because attention
does not take the order of the tokens into account, the position of each token is added to its representation before
the first layer.

---

A transformer that reads `The capital of France is` processes all these tokens at once. In every layer, each token can
attend to every other token, so `capital` and `France` directly influence each other, and the representation of the
last token gathers information from the whole sentence. Stacking many such layers is what lets a large model capture
complex relationships in a text.
"""


TRANSFORMER = _Transformer(
    key=DefinitionKey(
        name="transformer",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("transformer architecture", "transformer model"),
)

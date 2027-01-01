from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.attention import ATTENTION
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.neural_network_architecture import NEURAL_NETWORK_ARCHITECTURE
from definit_db.data.field.computer_science.neural_network_layer import NEURAL_NETWORK_LAYER
from definit_db.data.field.computer_science.parallelism import PARALLELISM
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.relation import RELATION
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Transformer(Definition):
    plain_mentions = (
        "processed",
        "processes",
        "Stacking",
    )

    def _get_content(self) -> str:
        return f"""
A transformer is a {NEURAL_NETWORK_ARCHITECTURE.key.get_reference(phrase="neural network architecture")} that
processes a
{SEQUENCE.key.get_reference()} of {TOKEN.key.get_reference(phrase="tokens")} using {ATTENTION.key.get_reference()} as
its main mechanism. In each {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layer")}, every
{TOKEN.key.get_reference(phrase="token")} is related directly to every other
{TOKEN.key.get_reference(phrase="token")} of the {SEQUENCE.key.get_reference(phrase="sequence")}, so the
{TOKEN.key.get_reference(phrase="tokens")} are processed in {PARALLELISM.key.get_reference(phrase="parallel")}, and a {RELATION.key.get_reference(phrase="relationship")} between distant
{TOKEN.key.get_reference(phrase="tokens")} is captured in a single
{NEURAL_NETWORK_LAYER.key.get_reference(phrase="layer")}. Because
{ATTENTION.key.get_reference(phrase="attention")} does not take the {ORDER.key.get_reference(phrase="order")} of the
{TOKEN.key.get_reference(phrase="tokens")} into account, the position of each {TOKEN.key.get_reference(phrase="token")}
is added to its representation before
the first {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layer")}.

---

A transformer that reads `The capital of France is` processes all these {TOKEN.key.get_reference(phrase="tokens")} at
once. In every {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layer")}, each
{TOKEN.key.get_reference(phrase="token")} can attend to every other
{TOKEN.key.get_reference(phrase="token")}, so `capital` and `France` directly influence each other, and the
representation of the last {TOKEN.key.get_reference(phrase="token")} gathers
{INFORMATION.key.get_reference(phrase="information")} from the whole sentence.
Stacking many such {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layers")} is what lets a large
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} capture
complex {RELATION.key.get_reference(phrase="relationships")} in a text.

:::question
What is the main mechanism of a transformer architecture?
- A) {ATTENTION.key.get_reference(phrase="Attention")}, relating every {TOKEN.key.get_reference(phrase="token")} directly to every other {TOKEN.key.get_reference(phrase="token")} in each {NEURAL_NETWORK_LAYER.key.get_reference(phrase="layer")}
- B) Guessing
- C) Repetition only
- D) Using only the {ORDER.key.get_reference(phrase="order")} of {TOKEN.key.get_reference(phrase="tokens")}
Correct: A
:::
"""


TRANSFORMER = _Transformer(
    key=DefinitionKey(
        name="transformer",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("transformer architecture", "transformer model"),
)

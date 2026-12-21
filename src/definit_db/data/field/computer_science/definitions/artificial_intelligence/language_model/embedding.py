from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.object import OBJECT
from definit_db.data.field.mathematics.definitions.fundamental.vector import VECTOR


class _Embedding(Definition):
    forms = ("embeddings",)

    plain_mentions = (
        "meaning",
        "measured",
        "process",
    )

    def _get_content(self) -> str:
        return f"""
An embedding is a {VECTOR.key.get_reference()} of {NUMBER.key.get_reference(phrase="numbers")} that represents an
{OBJECT.key.get_reference()}, such as a {TOKEN.key.get_reference()} or a piece of text, in a form that a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} can process. The values are not chosen by
hand: they are learned, so that {OBJECT.key.get_reference(phrase="objects")} with a similar meaning get similar
{VECTOR.key.get_reference(phrase="vectors")}. The similarity of meaning can then be measured by comparing
{NUMBER.key.get_reference(phrase="numbers")}.

---

The words `cat` and `kitten` can be represented by the {VECTOR.key.get_reference(phrase="vectors")} (0.9, 0.8, 0.1) and
(0.85, 0.75, 0.2), which are close to each other, while `car` may be represented by (0.1, 0.2, 0.9), far away from both.
Comparing the {VECTOR.key.get_reference(phrase="vectors")} shows that `kitten` is more similar to `cat` than to `car`,
although the {VECTOR.key.get_reference(phrase="vectors")} are only {NUMBER.key.get_reference(phrase="numbers")}.
"""


EMBEDDING = _Embedding(
    key=DefinitionKey(
        name="embedding",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("vector embedding", "embedding vector"),
)

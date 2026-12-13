from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.vocabulary import (
    VOCABULARY,
)
from definit_db.data.field.mathematics.definitions.fundamental.probability import PROBABILITY


class _NextTokenPrediction(Definition):
    def _get_content(self) -> str:
        return f"""
Next-token prediction is the task of predicting which {TOKEN.key.get_reference()} follows a given
{CONTEXT.key.get_reference()}. A {LANGUAGE_MODEL.key.get_reference(phrase="language model")} solves it by computing a
{PROBABILITY.key.get_reference()} for every token in the {VOCABULARY.key.get_reference()}, using only the tokens that
come before. It is the task a language model is trained on: during {TRAINING.key.get_reference()}, the model is shown
texts and learns to give a high probability to the token that actually comes next.

---

For the context `The cat sat on the`, the model may give the token ` mat` a probability of 0.4, ` floor` 0.2 and
` roof` 0.05, with the rest spread over other tokens. The model does not see what actually follows; it estimates the
probabilities from the preceding tokens alone.
"""


NEXT_TOKEN_PREDICTION = _NextTokenPrediction(
    key=DefinitionKey(
        name="next-token prediction",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

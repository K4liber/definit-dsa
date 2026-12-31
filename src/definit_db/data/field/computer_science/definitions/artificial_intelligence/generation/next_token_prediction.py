from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.vocabulary import (
    VOCABULARY,
)
from definit_db.data.field.mathematics.definitions.computation.computation import COMPUTATION
from definit_db.data.field.mathematics.definitions.fundamental.probability import PROBABILITY
from definit_db.data.field.mathematics.definitions.problem.solution import SOLUTION


class _NextTokenPrediction(Definition):
    def _get_content(self) -> str:
        return f"""
Next-token prediction is the task of predicting which {TOKEN.key.get_reference()} follows a given
{CONTEXT.key.get_reference()}. A {LANGUAGE_MODEL.key.get_reference(phrase="language model")} {SOLUTION.key.get_reference(phrase="solves")} it by {COMPUTATION.key.get_reference(phrase="calculating")} a
{PROBABILITY.key.get_reference()} for every {TOKEN.key.get_reference(phrase="token")} in the
{VOCABULARY.key.get_reference()}, using only the {TOKEN.key.get_reference(phrase="tokens")} that come before. It is the
task a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} is {TRAINING.key.get_reference(phrase="trained")} on: during {TRAINING.key.get_reference()},
the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is shown texts and learns to give a high
{PROBABILITY.key.get_reference(phrase="probability")} to the
{TOKEN.key.get_reference(phrase="token")} that actually comes next.

---

For the {CONTEXT.key.get_reference(phrase="context")} `The cat sat on the`, the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} may give the
{TOKEN.key.get_reference(phrase="token")} ` mat` a {PROBABILITY.key.get_reference(phrase="probability")}
of 0.4, ` floor` 0.2 and ` roof` 0.05, with the rest spread over other {TOKEN.key.get_reference(phrase="tokens")}. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} does not see what actually follows; it estimates the
{PROBABILITY.key.get_reference(phrase="probabilities")} from
the preceding {TOKEN.key.get_reference(phrase="tokens")} alone.
"""


NEXT_TOKEN_PREDICTION = _NextTokenPrediction(
    key=DefinitionKey(
        name="next-token prediction",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

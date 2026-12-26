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
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.mathematics.definitions.fundamental.condition import CONDITION
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _TextGeneration(Definition):
    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
Text generation is the process in which a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} produces new text
one {TOKEN.key.get_reference()} at a time. Starting from a given {CONTEXT.key.get_reference()}, the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} performs
{NEXT_TOKEN_PREDICTION.key.get_reference(phrase="next-token prediction")}, one {TOKEN.key.get_reference(phrase="token")}
is selected, and the selected {TOKEN.key.get_reference(phrase="token")} is added to the
{CONTEXT.key.get_reference(phrase="context")}. This step is repeated until a stopping
{CONDITION.key.get_reference(phrase="condition")} is met, so each
{TOKEN.key.get_reference(phrase="token")} is produced with all the previously produced
{TOKEN.key.get_reference(phrase="tokens")} in the {CONTEXT.key.get_reference(phrase="context")}, and the
{OUTPUT.key.get_reference(phrase="output")} is built
up as a growing
{SEQUENCE.key.get_reference()}.

---

Given the {PROMPT.key.get_reference(phrase="prompt")} `Once upon a time`, the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} first predicts and selects ` there`. The
{CONTEXT.key.get_reference(phrase="context")} is now `Once upon a time there`, from which the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} selects ` was`,
then ` a`, then ` little`. After a few more steps, the generated text
reads ` there was a little girl who lived in a village`.
"""


TEXT_GENERATION = _TextGeneration(
    key=DefinitionKey(
        name="text generation",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("generation",),
)

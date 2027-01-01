from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.next_token_prediction import NEXT_TOKEN_PREDICTION
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.sequence import SEQUENCE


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

:::question
A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} selects `there`, appends it to the {CONTEXT.key.get_reference(phrase="context")}, and then selects `was`. Which option describes this process?
- A) All at once
- B) By reversing the {SEQUENCE.key.get_reference(phrase="sequence")} of {TOKEN.key.get_reference(phrase="tokens")}
- C) By retrieving text from a database
- D) One {TOKEN.key.get_reference(phrase="token")} at a time: {NEXT_TOKEN_PREDICTION.key.get_reference(phrase="next token prediction")}, selection, adding the {TOKEN.key.get_reference(phrase="token")} to the {CONTEXT.key.get_reference(phrase="context")}, repeated until a stopping {CONDITION.key.get_reference(phrase="condition")} is met
Correct: D
:::
"""


TEXT_GENERATION = _TextGeneration(
    key=DefinitionKey(
        name="text generation",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("generation",),
)

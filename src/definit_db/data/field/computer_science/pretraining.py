from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.dataset import DATASET
from definit_db.data.field.computer_science.knowledge import KNOWLEDGE
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine import MACHINE
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.next_token_prediction import NEXT_TOKEN_PREDICTION
from definit_db.data.field.computer_science.pretrained_model import PRETRAINED_MODEL
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.computer_science.training_data import TRAINING_DATA
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.solution import SOLUTION


class _Pretraining(Definition):
    forms = ("pretrained",)
    plain_mentions = ("range",)

    def _get_content(self) -> str:
        return f"""
Pretraining is a common initial phase in the {TRAINING.key.get_reference()} of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is often {TRAINING.key.get_reference(phrase="trained")} on a massive
{DATASET.key.get_reference()} of text to {SOLUTION.key.get_reference(phrase="solve")} the task of
{NEXT_TOKEN_PREDICTION.key.get_reference(phrase="next token prediction")}. From its
{TRAINING_DATA.key.get_reference(phrase="training data")} it learns the regularities of the language and a wide
range of {KNOWLEDGE.key.get_reference()} that is expressed in texts. After pretraining, the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} can continue any text in a plausible
way, but it may not yet follow {INSTRUCTION.key.get_reference(phrase="instructions")} or answer questions well.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is pretrained on a large
{COLLECTION.key.get_reference()} of texts from the internet, books, and articles. The
{TRAINING.key.get_reference(phrase="training")} can run for months on many {MACHINE.key.get_reference(phrase="machines")}.
The {PRETRAINED_MODEL.key.get_reference(phrase="pretrained model")} continues the text `The capital of France is`
well. When it is given the
question `What is the capital of France?`, it may answer with another question, because questions in its
{TRAINING_DATA.key.get_reference(phrase="training data")} are often followed by more
questions.

:::question
A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is {TRAINING.key.get_reference(phrase="trained")} on massive text to predict what comes next. Which option best classifies this {TRAINING.key.get_reference(phrase="training")}?
- A) Classification
- B) Playing games
- C) Memorizing {INSTRUCTION.key.get_reference(phrase="instructions")}
- D) {NEXT_TOKEN_PREDICTION.key.get_reference(phrase="Next token prediction")} on a massive {DATASET.key.get_reference(phrase="dataset")} of text
Correct: D
:::
"""


PRETRAINING = _Pretraining(
    key=DefinitionKey(
        name="pretraining",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("pre-training",),
)

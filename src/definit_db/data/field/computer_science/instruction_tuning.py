from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.dataset import DATASET
from definit_db.data.field.computer_science.fine_tuning import FINE_TUNING
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.pretraining import PRETRAINING
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.label import LABEL


class _InstructionTuning(Definition):
    def _get_content(self) -> str:
        return f"""
Instruction tuning is a {FINE_TUNING.key.get_reference(phrase="fine-tuning")} in which a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} after {PRETRAINING.key.get_reference()} is {TRAINING.key.get_reference(phrase="trained")} on a
{DATASET.key.get_reference()} of pairs: an {INSTRUCTION.key.get_reference()} and a good answer to it. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} learns
to follow an {INSTRUCTION.key.get_reference(phrase="instruction")} that is written in natural language, instead of only
continuing a text. Instruction tuning improves the ability to give a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} a new task by describing it in a
{PROMPT.key.get_reference()}; a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} can also use a
{PROMPT.key.get_reference(phrase="prompt")} for a new task without this tuning.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} after
{PRETRAINING.key.get_reference(phrase="pretraining")} continues the text `The capital of France is` well.
When it is asked `What is the capital of France?`, it may continue with `What is the capital of Germany?`. After
instruction tuning on many pairs of questions and answers, the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} answers the same question with `Paris.`

:::question
After tuning on many {INSTRUCTION.key.get_reference(phrase="instruction")}-answer pairs, how should a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} answer a new question?
- A) Continue the question
- B) Give an answer
- C) Show images
- D) Play games
Correct: B
:::
"""


INSTRUCTION_TUNING = _InstructionTuning(
    key=DefinitionKey(
        name="instruction tuning",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("instruction fine-tuning",),
)

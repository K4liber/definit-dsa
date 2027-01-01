from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.inference import INFERENCE
from definit_db.data.field.computer_science.large_language_model import LARGE_LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.model_parameter import MODEL_PARAMETER
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.probability import PROBABILITY


class _KnowledgeDistillation(Definition):
    def _get_content(self) -> str:
        return f"""
Knowledge distillation is a method of {TRAINING.key.get_reference()} in which a small
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")}, the student, is {TRAINING.key.get_reference(phrase="trained")} to behave like a
larger {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}, the teacher. The student is {TRAINING.key.get_reference(phrase="trained")} to reproduce the
{OUTPUT.key.get_reference(phrase="outputs")} of the teacher, often the whole {DISTRIBUTION.key.get_reference()} of
{PROBABILITY.key.get_reference(phrase="probabilities")} that the teacher gives, instead of being {TRAINING.key.get_reference(phrase="trained")} only on the
original {DATA.key.get_reference()}. The student reaches a quality close to the one of the teacher with far fewer
{MODEL_PARAMETER.key.get_reference(phrase="parameters")}, which makes its {INFERENCE.key.get_reference()} faster and
cheaper.

---

A {LARGE_LANGUAGE_MODEL.key.get_reference(phrase="large language model")} answers a question with a
{PROBABILITY.key.get_reference(phrase="probability")} for every possible next
{TOKEN.key.get_reference(phrase="token")}. A small
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is {TRAINING.key.get_reference(phrase="trained")} on many questions to produce the same
{PROBABILITY.key.get_reference(phrase="probabilities")} as the large one. After
{TRAINING.key.get_reference(phrase="training")}, the small {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
answers almost as well as the large one, and it runs several
times faster.

:::question
A small {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is {TRAINING.key.get_reference(phrase="trained")} to match a large {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}'s {OUTPUT.key.get_reference(phrase="output")} {PROBABILITY.key.get_reference(phrase="probabilities")}. Which option describes the small {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}'s task?
- A) Behave like a larger {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}, the teacher, often reproducing its whole {DISTRIBUTION.key.get_reference(phrase="distribution")} of {PROBABILITY.key.get_reference(phrase="probabilities")}
- B) Ignore the teacher
- C) {TRAINING.key.get_reference(phrase="Train")} the teacher
- D) Use more memory
Correct: A
:::
"""


KNOWLEDGE_DISTILLATION = _KnowledgeDistillation(
    key=DefinitionKey(
        name="knowledge distillation",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("distillation",),
)

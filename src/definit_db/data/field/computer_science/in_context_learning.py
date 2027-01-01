from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.few_shot_prompting import FEW_SHOT_PROMPTING
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.model_parameter import MODEL_PARAMETER
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.computer_science.training_data import TRAINING_DATA
from definit_db.data.field.mathematics.solution import SOLUTION


class _InContextLearning(Definition):
    def _get_content(self) -> str:
        return f"""
In-context learning is the ability of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} to learn a new task from the examples that are given
in its {PROMPT.key.get_reference()}, without any change of its
{MODEL_PARAMETER.key.get_reference(phrase="parameters")}. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} treats the examples as a part of the
{CONTEXT.key.get_reference()} and follows the pattern that they show.
{FEW_SHOT_PROMPTING.key.get_reference(phrase="Few-shot prompting")} is the usual way of using in-context learning.

---

A {PROMPT.key.get_reference(phrase="prompt")} contains 20 pairs of a question and an answer, all written in a made-up
style, followed by a new question. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} answers in the
same style, although this style is not in its
{TRAINING_DATA.key.get_reference(phrase="training data")} and its
{MODEL_PARAMETER.key.get_reference(phrase="parameters")} were not changed. Everything that the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} uses to {SOLUTION.key.get_reference(phrase="solve")} the
task is in the {CONTEXT.key.get_reference(phrase="context")}.

:::question
What distinguishes in-context learning from {TRAINING.key.get_reference(phrase="training")}?
- A) It changes the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}'s {MODEL_PARAMETER.key.get_reference(phrase="parameters")}
- B) It requires new {TRAINING_DATA.key.get_reference(phrase="training data")}
- C) The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} learns a new task from examples in its {PROMPT.key.get_reference(phrase="prompt")} without any change of its {MODEL_PARAMETER.key.get_reference(phrase="parameters")}
- D) It uses scores
Correct: C
:::
"""


IN_CONTEXT_LEARNING = _InContextLearning(
    key=DefinitionKey(
        name="in-context learning",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("ICL",),
)

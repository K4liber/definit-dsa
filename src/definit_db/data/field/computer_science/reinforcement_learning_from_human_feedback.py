from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.model_parameter import MODEL_PARAMETER
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.reinforcement_learning import REINFORCEMENT_LEARNING
from definit_db.data.field.computer_science.reward import REWARD
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.randomness import RANDOMNESS


class _ReinforcementLearningFromHumanFeedback(Definition):
    def _get_content(self) -> str:
        return f"""
Reinforcement learning from human feedback is a {TRAINING.key.get_reference()} method for
{LANGUAGE_MODEL.key.get_reference(phrase="language models")} that uses
{REINFORCEMENT_LEARNING.key.get_reference(phrase="reinforcement learning")} with a
{REWARD.key.get_reference(phrase="reward")} that comes from human
judgments. People compare pairs of {COMPLETION.key.get_reference(phrase="completions")} and say which one is better.
From these comparisons, a second {MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")}, the
{REWARD.key.get_reference(phrase="reward")}
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}, is {TRAINING.key.get_reference(phrase="trained")} to predict which
{COMPLETION.key.get_reference(phrase="completion")} people prefer. The
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} is then {TRAINING.key.get_reference(phrase="trained")} to produce
{COMPLETION.key.get_reference(phrase="completions")} that the {REWARD.key.get_reference(phrase="reward")}
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} rates as high.

---

For the {PROMPT.key.get_reference()} `Explain how rain forms`, the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} produces two answers, A and B. A person judges A as clearer
than B. Many thousands of such comparisons are collected, and a {REWARD.key.get_reference(phrase="reward")}
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is {TRAINING.key.get_reference(phrase="trained")} on them. The
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} is then {TRAINING.key.get_reference(phrase="trained")} with
{REINFORCEMENT_LEARNING.key.get_reference(phrase="reinforcement learning")}: it produces answers, the
{REWARD.key.get_reference(phrase="reward")}
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} rates them, and the
{MODEL_PARAMETER.key.get_reference(phrase="parameters")} of the
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} are changed in the direction of higher ratings.

:::question
People compare pairs of {COMPLETION.key.get_reference(phrase="completions")}, and a {REWARD.key.get_reference(phrase="reward")} {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} learns from their judgments. Which option identifies the source of the {REWARD.key.get_reference(phrase="reward")}?
- A) A game engine
- B) The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} itself
- C) {RANDOMNESS.key.get_reference(phrase="Random")} numbers
- D) Human judgments: people compare pairs of {COMPLETION.key.get_reference(phrase="completions")} and say which is better, {TRAINING.key.get_reference(phrase="training")} a {REWARD.key.get_reference(phrase="reward")} {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
Correct: D
:::
"""


REINFORCEMENT_LEARNING_FROM_HUMAN_FEEDBACK = _ReinforcementLearningFromHumanFeedback(
    key=DefinitionKey(
        name="reinforcement learning from human feedback",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("RLHF",),
)

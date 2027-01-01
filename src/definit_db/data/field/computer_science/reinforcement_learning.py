from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.agent import AGENT
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.machine_learning import MACHINE_LEARNING
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.reward import REWARD
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.randomness import RANDOMNESS


class _ReinforcementLearning(Definition):
    plain_mentions = ("called",)

    def _get_content(self) -> str:
        return f"""
Reinforcement learning is the part of
{MACHINE_LEARNING.key.get_reference(phrase="machine learning")} in which a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")}, called the
{AGENT.key.get_reference(phrase="agent")}, learns how to act
by trial and error. The {AGENT.key.get_reference(phrase="agent")} interacts with an environment: it
takes an action, observes the new situation, and receives a {REWARD.key.get_reference(phrase="reward")}. It learns
to choose the actions that give
the highest total {REWARD.key.get_reference(phrase="reward")} over time. It is not told which action is the right
one in each situation.

---

A {PROGRAM.key.get_reference()} learns to play a game by playing it many times against itself. After every game it
receives a {REWARD.key.get_reference(phrase="reward")}: 1 for a win, -1 for a loss, and 0 for a draw. In the
beginning it moves at
{RANDOMNESS.key.get_reference(phrase="random")}. Over many
games it learns to prefer the moves that lead to wins, because these moves give a higher total
{REWARD.key.get_reference(phrase="reward")}.

:::question
An {AGENT.key.get_reference(phrase="agent")} takes actions, observes the new situation, receives {REWARD.key.get_reference(phrase="rewards")}, and improves its total {REWARD.key.get_reference(phrase="reward")} over time. Which option describes how it learns?
- A) From {LABEL.key.get_reference(phrase="labeled")} examples
- B) From a teacher {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
- C) By trial and error: it takes an action, observes the new situation, and receives a {REWARD.key.get_reference(phrase="reward")}, learning to choose actions with the highest total {REWARD.key.get_reference(phrase="reward")}
- D) By memorizing {DATA.key.get_reference(phrase="data")}
Correct: C
:::
"""


REINFORCEMENT_LEARNING = _ReinforcementLearning(
    key=DefinitionKey(
        name="reinforcement learning",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("RL",),
)

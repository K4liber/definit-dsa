from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.agents.agent import AGENT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning import (
    MACHINE_LEARNING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.reward import REWARD
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.mathematics.definitions.fundamental.randomness import RANDOMNESS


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
"""


REINFORCEMENT_LEARNING = _ReinforcementLearning(
    key=DefinitionKey(
        name="reinforcement learning",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("RL",),
)

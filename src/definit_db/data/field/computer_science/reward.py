from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _Reward(Definition):
    forms = ("rewards",)

    def _get_content(self) -> str:
        return """
A reward is a number a learning system receives as feedback after an action. It guides the system toward choices
that give higher total rewards over time.

---

A game gives a reward of 1 for a win, 0 for a draw and -1 for a loss.

:::question
After a win, a learning system receives 1; after a loss, it receives -1. Which option best classifies these numbers?
- A) A loss
- B) A penalty
- C) A hint
- D) A number a learning system receives as feedback after an action, guiding it toward choices with higher total rewards
Correct: D
:::
"""


REWARD = _Reward(
    key=DefinitionKey(name="reward", field=FieldName.COMPUTER_SCIENCE),
)

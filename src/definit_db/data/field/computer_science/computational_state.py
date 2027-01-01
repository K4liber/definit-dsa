from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _ComputationalState(Definition):
    forms = ("state", "states")

    def _get_content(self) -> str:
        return """
The state of a system consists of the details about it at a particular
moment that, together with what happens next, determine how it can continue.

---

For a light that can only be on or off, the current state shows what will happen when we press the switch.

:::question
In this example, what does the light's current state show?
- A) The color of the light
- B) What will happen when we press the switch
- C) How many lights there are
- D) How old the light is
Correct: B
:::
"""


COMPUTATIONAL_STATE = _ComputationalState(
    key=DefinitionKey(name="computational state", field=FieldName.COMPUTER_SCIENCE),
)

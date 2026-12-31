from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.computational_state import COMPUTATIONAL_STATE


class _StateTransition(Definition):
    forms = ("transition", "transitions", "state transitions")

    def _get_content(self) -> str:
        return f"""
A transition is a change from one {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} to another according to
a rule. A rule can also leave the {COMPUTATIONAL_STATE.key.get_reference(phrase="state")} unchanged.

---

Pressing a switch takes a light from off to on. Pressing it again gives the transition from on to off.
"""


STATE_TRANSITION = _StateTransition(
    key=DefinitionKey(name="state transition", field=FieldName.COMPUTER_SCIENCE),
)

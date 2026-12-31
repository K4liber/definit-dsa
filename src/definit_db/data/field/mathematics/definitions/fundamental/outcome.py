from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT


class _Outcome(Definition):
    forms = ("outcomes",)

    def _get_content(self) -> str:
        return f"""
An outcome is one of the things that can happen after an action or a choice. It can be the
{OUTPUT.key.get_reference()} itself or an effect of that {OUTPUT.key.get_reference()}.

---

You need a 4 to win a game. You roll a die and it shows 4. The outcome of the roll is 4,
and the outcome of the game is a win.
"""


OUTCOME = _Outcome(
    key=DefinitionKey(
        name="outcome",
        field=FieldName.MATHEMATICS,
    ),
)

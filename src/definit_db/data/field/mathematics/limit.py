from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.point import POINT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.sine import SINE


class _Limit(Definition):
    forms = (
        "limits",
        "limited",
        "limiting",
    )

    def _get_content(self) -> str:
        return f"""
The value that a {FUNCTION.key.get_reference()} or {SEQUENCE.key.get_reference()} approaches as the 
{INPUT_DATA.key.get_reference(phrase="input")} or {INDEX.key.get_reference()} gets arbitrarily close to some {POINT.key.get_reference(phrase="point")}
(or grows without end). The limit need not be reached — what matters is the trend of approach, not the value at any 
single {POINT.key.get_reference(phrase="point")}.

---

As x approaches 0, the {FUNCTION.key.get_reference()} f(x) = ({SINE.key.get_reference(phrase="sin")} x) / x
approaches the number
1, even though f(0) itself is undefined. We write lim(x → 0) ({SINE.key.get_reference(phrase="sin")} x) / x = 1: 1
is the limit, the value being
approached, regardless of whether the {FUNCTION.key.get_reference(phrase="function")} ever takes that value.

:::question
What is the name for the value that a {FUNCTION.key.get_reference(phrase="function")} or {SEQUENCE.key.get_reference(phrase="sequence")} approaches as the {INPUT_DATA.key.get_reference(phrase="input")} gets arbitrarily close to a {POINT.key.get_reference(phrase="point")}, whether or not it is ever reached?
- A) A maximum
- B) A {POINT.key.get_reference(phrase="point")}
- C) A limit
- D) An endpoint
Correct: C
:::
"""


LIMIT = _Limit(
    key=DefinitionKey(
        name="limit",
        field=FieldName.MATHEMATICS,
    )
)

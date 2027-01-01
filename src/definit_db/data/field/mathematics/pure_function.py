from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.call import CALL
from definit_db.data.field.mathematics.determinism import DETERMINISM
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.result import RESULT


class _PureFunction(Definition):
    forms = ("pure functions",)

    def _get_content(self) -> str:
        return f"""
A {FUNCTION.key.get_reference()} that always returns the same {RESULT.key.get_reference(phrase="result")} for the same
{INPUT_DATA.key.get_reference("input")}. Pure functions are {DETERMINISM.key.get_reference(phrase="deterministic")} and
depend only on their {INPUT_DATA.key.get_reference(phrase="input")} values to produce their
{OUTPUT.key.get_reference(phrase="output")} values.

---

f(x) = x + 1 is a pure function: {CALL.key.get_reference(phrase="calling")} it with the
number 3 always returns 4. A
{FUNCTION.key.get_reference(phrase="function")} that returns the current time is not pure, because its
{OUTPUT.key.get_reference(phrase="output")} changes
between {CALL.key.get_reference(phrase="calls")}.

:::question
In this example, why is the {FUNCTION.key.get_reference(phrase="function")} that returns the current time not pure?
- A) Because it has no {INPUT_DATA.key.get_reference(phrase="input")}
- B) Because it is too slow
- C) Because its {OUTPUT.key.get_reference(phrase="output")} changes between {CALL.key.get_reference(phrase="calls")} with the same {INPUT_DATA.key.get_reference(phrase="input")}
- D) Because it returns a number
Correct: C
:::
"""


PURE_FUNCTION = _PureFunction(DefinitionKey(name="pure function", field=FieldName.MATHEMATICS))

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.call import CALL
from definit_db.data.field.mathematics.definitions.fundamental.determinism import DETERMINISM
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT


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
{NUMBER.key.get_reference(phrase="number")} 3 always returns 4. A
{FUNCTION.key.get_reference(phrase="function")} that returns the current time is not pure, because its
{OUTPUT.key.get_reference(phrase="output")} changes
between {CALL.key.get_reference(phrase="calls")}.
"""


PURE_FUNCTION = _PureFunction(DefinitionKey(name="pure function", field=FieldName.MATHEMATICS))

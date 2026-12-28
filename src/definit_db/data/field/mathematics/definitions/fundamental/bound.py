from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.expression import EXPRESSION
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.interval import INTERVAL
from definit_db.data.field.mathematics.definitions.fundamental.sine import SINE
from definit_db.data.field.mathematics.definitions.problem.constraint import CONSTRAINT


class _Bound(Definition):
    forms = ("bounded", "bounds")

    plain_mentions = (
        "limit",
        "point",
        "reference",
    )

    def _get_content(self) -> str:
        return f"""
A limit on the values that a {FUNCTION.key.get_reference()} or {EXPRESSION.key.get_reference()} can take. A bound 
{CONSTRAINT.key.get_reference(phrase="constrains")} or restricts the {INTERVAL.key.get_reference(phrase="range")} or growth of values, providing a reference
point for comparison.

---

The {FUNCTION.key.get_reference()} f(x) = {SINE.key.get_reference(phrase="sin")}(x) only ever produces values
between -1 and 1. The
number 1 is a bound: no matter which {INPUT_DATA.key.get_reference(phrase="input")} is chosen,
the
{FUNCTION.key.get_reference(phrase="function")} never exceeds it.
"""


BOUND = _Bound(
    key=DefinitionKey(
        name="bound",
        field=FieldName.MATHEMATICS,
    )
)

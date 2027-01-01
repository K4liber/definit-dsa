from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.infinity import INFINITY
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.term import TERM


class _LowerOrderTerm(Definition):
    forms = ("lower-order terms",)

    def _get_content(self) -> str:
        return f"""
A {TERM.key.get_reference()} of an {EXPRESSION.key.get_reference()} or {FUNCTION.key.get_reference()} that grows
more slowly than the leading {TERM.key.get_reference(phrase="term")} as the
{INPUT_DATA.key.get_reference(phrase="input")} grows toward
{INFINITY.key.get_reference()}. Its share of the {RESULT.key.get_reference(phrase="result")} keeps shrinking, so it
can be ignored when only the growth
for large {INPUT_DATA.key.get_reference(phrase="inputs")} matters.

---

In f(n) = 3n² + 5n + 7, the {TERM.key.get_reference(phrase="terms")} 5n and 7 are lower-order terms next to the
leading {TERM.key.get_reference(phrase="term")} 3n². At n = 10 they
contribute 57 of the total 357 (about 16%), but at n = 100 only 507 of 30 507 (about 2%), so for large n they can
be ignored.

:::question
In this example, which {TERM.key.get_reference(phrase="terms")} are lower-order terms?
- A) 3n² only
- B) All three {TERM.key.get_reference(phrase="terms")}
- C) No {TERM.key.get_reference(phrase="terms")}
- D) 5n and 7
Correct: D
:::
"""


LOWER_ORDER_TERM = _LowerOrderTerm(
    key=DefinitionKey(
        name="lower-order term",
        field=FieldName.MATHEMATICS,
    ),
)

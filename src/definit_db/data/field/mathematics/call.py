from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.result import RESULT


class _Call(Definition):
    forms = (
        "calling",
        "calls",
        "called",
    )

    plain_mentions = ("means",)

    def _get_content(self) -> str:
        return f"""
A single use of a {FUNCTION.key.get_reference()}: the {FUNCTION.key.get_reference(phrase="function")} starts with
the given {INPUT_DATA.key.get_reference(phrase="input")}, runs, and returns its
{RESULT.key.get_reference(phrase="result")}. Using the same
{FUNCTION.key.get_reference(phrase="function")}
several times means making several calls, and every call has its own {INPUT_DATA.key.get_reference(phrase="input")}
and its own {RESULT.key.get_reference(phrase="result")}.

---

For f(x) = x + 1, one call with the {INPUT_DATA.key.get_reference(phrase="input")} 3 returns 4. Using the
{FUNCTION.key.get_reference(phrase="function")} again with the {INPUT_DATA.key.get_reference(phrase="input")} 5 is a
second call, and it returns 6.

:::question
In this example, how many calls were made?
- A) One
- B) Two: each call is a single use of the {FUNCTION.key.get_reference(phrase="function")} with its own {INPUT_DATA.key.get_reference(phrase="input")} and its own {RESULT.key.get_reference(phrase="result")}
- C) Four
- D) None
Correct: B
:::
"""


CALL = _Call(
    key=DefinitionKey(
        name="call",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["function call", "invocation"],
)

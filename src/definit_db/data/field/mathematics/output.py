from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.result import RESULT


class _Output(Definition):
    forms = ("outputs",)

    plain_mentions = ("machine",)

    def _get_content(self) -> str:
        return f"""
The {RESULT.key.get_reference()} that something produces: what comes out at the end, after it has done its work. The
same thing can produce different outputs at different times.

---

For f(x) = x + 1, the output is 4 when x is 3 and 6 when x is 5. For a coffee machine, the output is the coffee that
comes out at the end.

:::question
In this example, what is 4 when x is 3?
- A) The {RESULT.key.get_reference(phrase="result")} that f produces for x = 3
- B) A value that f accepts
- C) A fixed value that never changes
- D) An {OBJECT.key.get_reference(phrase="object")} that f changes
Correct: A
:::
"""


OUTPUT = _Output(
    key=DefinitionKey(
        name="output",
        field=FieldName.MATHEMATICS,
    ),
)

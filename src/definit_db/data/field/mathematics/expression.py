from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.result import RESULT


class _Expression(Definition):
    forms = ("expressions",)

    plain_mentions = ("combination",)

    def _get_content(self) -> str:
        return f"""
A combination of {OBJECT.key.get_reference(phrase="objects")} and
{OPERATION.key.get_reference(phrase="operations")} that represents a value. When evaluated, it produces a
{RESULT.key.get_reference(phrase="result")}.

---

2 + 3 is an expression: combining the {OBJECT.key.get_reference(phrase="objects")} 2 and 3 with the addition
{OPERATION.key.get_reference(phrase="operation")} produces the {RESULT.key.get_reference(phrase="result")} 5.

:::question
What is "2 + 3"?
- A) An {OPERATION.key.get_reference(phrase="operation")} with no {OBJECT.key.get_reference(phrase="objects")}
- B) A {RESULT.key.get_reference(phrase="result")} that needs no work
- C) A combination of {OBJECT.key.get_reference(phrase="objects")} and {OPERATION.key.get_reference(phrase="operations")} that represents a value and produces the {RESULT.key.get_reference(phrase="result")} 5 when evaluated
- D) A single {OBJECT.key.get_reference(phrase="object")}
Correct: C
:::
"""


EXPRESSION = _Expression(
    key=DefinitionKey(
        name="expression",
        field=FieldName.MATHEMATICS,
    )
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT


class _Result(Definition):
    forms = (
        "results",
        "resulting",
    )

    plain_mentions = (
        "address",
        "listed",
        "process",
    )

    def _get_content(self) -> str:
        return f"""
A result is the {OBJECT.key.get_reference()} obtained at the end of a process, when what was being worked on is
finished. Before the end there is no result yet, and the same process can give different results when it is carried
out differently or on different things.

---

Adding 2 and 3 by hand is a process whose result is 5. Looking for a name in a phone book is a process whose result
is the address that is found, or the finding that the name is not listed.

:::question
In this example, when is 5 the result of adding 2 and 3?
- A) Before the process starts
- B) Whenever the process is carried out differently
- C) At the end of the process, when what was being worked on is finished
- D) Only when the process gives a different {OBJECT.key.get_reference(phrase="object")} each time
Correct: C
:::
"""


RESULT = _Result(
    key=DefinitionKey(
        name="result",
        field=FieldName.MATHEMATICS,
    ),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT


class _ApplicationProgrammingInterface(Definition):
    def _get_content(self) -> str:
        return f"""
An application programming interface specifies how one {PROGRAM.key.get_reference(phrase="program")}
can interact with another. It describes what the {PROGRAM.key.get_reference(phrase="program")}
can request, which {INPUT_DATA.key.get_reference(phrase="inputs")} each request accepts,
and what {OUTPUT.key.get_reference(phrase="output")} it returns.

---

An API provides `larger(a, b)`. It accepts two numbers as {INPUT_DATA.key.get_reference(phrase="inputs")}
and returns the larger number. A {PROGRAM.key.get_reference(phrase="program")} can use `larger(3, 7)`
and receive `7` as the {OUTPUT.key.get_reference(phrase="output")}.

:::question
`larger(8, 3)` returns `8`. Which option describes the rules that make this request possible?
- A) The speed of a {COMPUTER.key.get_reference(phrase="computer")}
- B) The {OUTPUT.key.get_reference(phrase="output")} of a screen
- C) The {STORAGE.key.get_reference(phrase="storage")} of {DATA.key.get_reference(phrase="data")}
- D) How one {PROGRAM.key.get_reference(phrase="program")} can interact with another: what it can request, which {INPUT_DATA.key.get_reference(phrase="inputs")} each request accepts, and what {OUTPUT.key.get_reference(phrase="output")} it returns
Correct: D
:::
"""


APPLICATION_PROGRAMMING_INTERFACE = _ApplicationProgrammingInterface(
    key=DefinitionKey(
        name="application programming interface",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("API",),
)

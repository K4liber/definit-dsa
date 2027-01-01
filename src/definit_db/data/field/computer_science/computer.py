from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.output import OUTPUT


class _Computer(Definition):
    forms = ("computers",)

    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
A device that can execute {INSTRUCTION.key.get_reference(phrase="instructions")}
to process {INFORMATION.key.get_reference()} and perform tasks automatically. A computer can {STORAGE.key.get_reference(phrase="store")}, retrieve, and
manipulate {DATA.key.get_reference(phrase="data")} according to {INSTRUCTION.key.get_reference(phrase="instructions")}.

---

A pocket calculator is a simple computer: it takes numbers such as 7 and 5 as
{INPUT_DATA.key.get_reference(phrase="input data")}, follows the built-in {INSTRUCTION.key.get_reference(phrase="instruction")} "multiply",
and {OUTPUT.key.get_reference(phrase="outputs")} the {DATA.key.get_reference(phrase="data")} 35.

:::question
In this example, why is a pocket calculator a simple computer?
- A) Because it has a screen
- B) Because it executes {INSTRUCTION.key.get_reference(phrase="instructions")}: it takes {INPUT_DATA.key.get_reference(phrase="input data")} 7 and 5, follows the {INSTRUCTION.key.get_reference(phrase="instruction")} "multiply", and {OUTPUT.key.get_reference(phrase="outputs")} 35
- C) Because it is small
- D) Because it uses batteries
Correct: B
:::
"""


COMPUTER = _Computer(DefinitionKey(name="computer", field=FieldName.COMPUTER_SCIENCE))

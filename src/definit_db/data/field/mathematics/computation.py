from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.transformation import TRANSFORMATION


class _Computation(Definition):
    forms = (
        "calculating",
        "computational",
        "computationally",
        "computations",
        "compute",
        "computed",
        "computes",
        "precompute",
        "recompute",
        "recomputes",
        "recomputing",
        "precomputed",
        "recomputed",
        "calculate",
        "computable",
    )

    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
Computation is the process of {TRANSFORMATION.key.get_reference(phrase="transforming")} {INPUT_DATA.key.get_reference("input")} into {OUTPUT.key.get_reference()} by
carrying out a {SEQUENCE.key.get_reference()} of well-defined {INSTRUCTION.key.get_reference("instructions")} according
to fixed rules.

---

Adding two numbers by hand is a computation: starting from the
{INPUT_DATA.key.get_reference("input")} 2 and 3, you follow a {SEQUENCE.key.get_reference()} of
{INSTRUCTION.key.get_reference("instructions")} (align the {DIGIT.key.get_reference(phrase="digits")}, add them,
carry if needed) to produce the {OUTPUT.key.get_reference()} 5.

:::question
What is computation?
- A) A {RANDOMNESS.key.get_reference(phrase="random")} process
- B) The process of {TRANSFORMATION.key.get_reference(phrase="transforming")} {INPUT_DATA.key.get_reference(phrase="input")} into {OUTPUT.key.get_reference(phrase="output")} by carrying out a {SEQUENCE.key.get_reference(phrase="sequence")} of well-defined {INSTRUCTION.key.get_reference(phrase="instructions")}
- C) A single {INSTRUCTION.key.get_reference(phrase="instruction")}
- D) A {STORAGE.key.get_reference(phrase="storage")} medium
Correct: B
:::
"""


COMPUTATION = _Computation(
    key=DefinitionKey(
        name="computation",
        field=FieldName.MATHEMATICS,
    )
)

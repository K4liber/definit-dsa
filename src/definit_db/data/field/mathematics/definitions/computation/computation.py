from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.digit import DIGIT
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.instruction import INSTRUCTION
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE
from definit_db.data.field.mathematics.definitions.fundamental.transformation import TRANSFORMATION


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
        "computing",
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

Adding two {NUMBER.key.get_reference(phrase="numbers")} by hand is a computation: starting from the
{INPUT_DATA.key.get_reference("input")} 2 and 3, you follow a {SEQUENCE.key.get_reference()} of
{INSTRUCTION.key.get_reference("instructions")} (align the {DIGIT.key.get_reference(phrase="digits")}, add them,
carry if needed) to produce the {OUTPUT.key.get_reference()} 5.
"""


COMPUTATION = _Computation(
    key=DefinitionKey(
        name="computation",
        field=FieldName.MATHEMATICS,
    )
)

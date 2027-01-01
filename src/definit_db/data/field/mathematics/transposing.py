from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.matrix import MATRIX
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.order import ORDER


class _Transposing(Definition):
    forms = ("transpose",)

    def _get_content(self) -> str:
        return f"""
Transposing is an {OPERATION.key.get_reference(phrase="operation")} on a {MATRIX.key.get_reference(phrase="matrix")}
that exchanges its rows and columns. For a {MATRIX.key.get_reference(phrase="matrix")} A, the transpose A^T has the
entry at row i and column j equal to the entry at row j and column i of A. If A has m rows and n columns, then A^T has n
rows and m columns.

---

Transpose the {MATRIX.key.get_reference(phrase="matrix")} A with rows ("1", "2", "3") and ("4", "5", "6"). Reading its
columns as the new rows gives A^T with rows ("1", "4"), ("2", "5"), and ("3", "6"): the 2-by-3
{MATRIX.key.get_reference(phrase="matrix")} becomes a 3-by-2 {MATRIX.key.get_reference(phrase="matrix")}, and the entry
"6" at row 2, column 3 of A moves to row 3, column 2 of A^T.

:::question
Transposing is an {OPERATION.key.get_reference(phrase="operation")} on a {MATRIX.key.get_reference(phrase="matrix")}. What does it do?
- A) Reverses the {ORDER.key.get_reference(phrase="order")} of its rows
- B) Multiplies all entries by 2
- C) Exchanges its rows and columns
- D) Removes the last row
Correct: C
:::
"""


TRANSPOSING = _Transposing(
    key=DefinitionKey(
        name="transposing",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["matrix transposition"],
)

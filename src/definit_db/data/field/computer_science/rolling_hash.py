from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.constant import CONSTANT
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.hash import HASH
from definit_db.data.field.mathematics.hash_function import HASH_FUNCTION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.modulo_operation import MODULO_OPERATION
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.polynomial import POLYNOMIAL
from definit_db.data.field.mathematics.product import PRODUCT
from definit_db.data.field.mathematics.radix import RADIX
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.window import WINDOW


class _RollingHash(Definition):
    plain_mentions = (
        "leaves",
        "scale",
    )

    def _get_content(self) -> str:
        return f"""
A rolling hash is an approach designed to enable {EFFICIENCY.key.get_reference(phrase="efficient")} execution of the 
{HASH_FUNCTION.key.get_reference(phrase="hash function")} when the {INPUT_DATA.key.get_reference(phrase="input data")} is modified 
incrementally, such as when a {WINDOW.key.get_reference(phrase="window")} of fixed size moves over a
{SEQUENCE.key.get_reference(phrase="sequence")}.

The {HASH.key.get_reference(phrase="hash")} of a {WINDOW.key.get_reference(phrase="window")} [a₀, a₁, ...,
a_{{k-1}}] is defined as a {POLYNOMIAL.key.get_reference(phrase="polynomial")} in a
{RADIX.key.get_reference(phrase="base")} b ({MODULO_OPERATION.key.get_reference(phrase="mod")} m):

  h = (a₀·b^{{k-1}} + a₁·b^{{k-2}} + ... + a_{{k-1}}·b^0) {MODULO_OPERATION.key.get_reference(phrase="mod")} m

When the {WINDOW.key.get_reference(phrase="window")} slides by one — the leftmost
{ITEM.key.get_reference(phrase="element")} a_out leaves and a new {ITEM.key.get_reference(phrase="element")} a_in
enters on the right —
the new {HASH.key.get_reference(phrase="hash")} reuses the old one instead of {COMPUTATION.key.get_reference(phrase="recomputing")} from scratch:

  h_new = (b·(h_old − a_out·b^{{k-1}}) + a_in) {MODULO_OPERATION.key.get_reference(phrase="mod")} m

So each slide costs only a {CONSTANT.key.get_reference(phrase="constant")}
number of {OPERATION.key.get_reference(phrase="operations")} (subtract,
multiply, add, {MODULO_OPERATION.key.get_reference(phrase="mod")}) regardless of the
{WINDOW.key.get_reference(phrase="window")} length k, instead of the k
{PRODUCT.key.get_reference(phrase="multiplications")} and additions a full {COMPUTATION.key.get_reference(phrase="recompute")} would need.

---

{WINDOW.key.get_reference(phrase="Window")} length k = 3, {RADIX.key.get_reference(phrase="base")} b = 10,
{MODULO_OPERATION.key.get_reference(phrase="modulus")}
m = 1000, over the {SEQUENCE.key.get_reference(phrase="sequence")}
[4, 7, 2, 9, 1]. A naive {HASH_FUNCTION.key.get_reference(phrase="hash function")} {COMPUTATION.key.get_reference(phrase="recomputes")} every
{WINDOW.key.get_reference(phrase="window")} from
scratch (k = 3 {PRODUCT.key.get_reference(phrase="multiplications")} + additions per
{WINDOW.key.get_reference(phrase="window")}):


naive [4, 7, 2] → 4·100 + 7·10 + 2 = 472 -> (3 mults + 2 adds)

naive [7, 2, 9] → 7·100 + 2·10 + 9 = 729 -> (3 mults + 2 adds)

naive [2, 9, 1] → 2·100 + 9·10 + 1 = 291 -> (3 mults + 2 adds)

total: 9 mults + 6 adds  over 3 {WINDOW.key.get_reference(phrase="windows")}


A rolling hash {COMPUTATION.key.get_reference(phrase="computes")} the first {WINDOW.key.get_reference(phrase="window")} in full, then each later
{WINDOW.key.get_reference(phrase="window")} in {BIG_O_NOTATION.key.get_reference(phrase="O(1)")} using the slide formula
(b^{{k-1}} = 10^2 = 100 is {COMPUTATION.key.get_reference(phrase="precomputed")} once):


h([4, 7, 2]) = 472 (initial: 3 mults + 2 adds)


slide to [7, 2, 9]: a_out = 4, a_in = 9

h_new = (10·(472 − 4·100) + 9) {MODULO_OPERATION.key.get_reference(phrase="mod")} 1000

= (10·72 + 9) {MODULO_OPERATION.key.get_reference(phrase="mod")} 1000

= 729 (1 sub, 1 mult, 1 add)


slide to [2, 9, 1]:  a_out = 7, a_in = 1

h_new = (10·(729 − 7·100) + 1) {MODULO_OPERATION.key.get_reference(phrase="mod")} 1000

= (10·29 + 1) {MODULO_OPERATION.key.get_reference(phrase="mod")} 1000

= 291 (1 sub, 1 mult, 1 add)

total: 5 mults + 4 adds over 3 {WINDOW.key.get_reference(phrase="windows")}


The naive cost grows as O(k) per {WINDOW.key.get_reference(phrase="window")}, so over n positions it is O(n·k); the
rolling hash pays O(k) once
and then {BIG_O_NOTATION.key.get_reference(phrase="O(1)")} per slide, for O(n + k) total. As k grows, the savings scale accordingly.

:::question
A {WINDOW.key.get_reference(phrase="window")} slides from `[4, 7, 2]` to `[7, 2, 9]`. Which option describes the main benefit of updating the {HASH.key.get_reference(phrase="hash")} from the previous value?
- A) It never collides
- B) It uses no memory
- C) It {COMPUTATION.key.get_reference(phrase="recomputes")} the {HASH.key.get_reference(phrase="hash")} for the whole {SEQUENCE.key.get_reference(phrase="sequence")} on every change
- D) It enables {EFFICIENCY.key.get_reference(phrase="efficient")} {HASH.key.get_reference(phrase="hash")} {COMPUTATION.key.get_reference(phrase="computation")} when {INPUT_DATA.key.get_reference(phrase="input")} is modified incrementally, such as a {WINDOW.key.get_reference(phrase="window")} sliding over a {SEQUENCE.key.get_reference(phrase="sequence")}
Correct: D
:::
"""


ROLLING_HASH = _RollingHash(
    key=DefinitionKey(
        name="rolling_hash",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

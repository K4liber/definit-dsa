from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.constant_factor import CONSTANT_FACTOR
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.lower_order_term import LOWER_ORDER_TERM
from definit_db.data.field.mathematics.definitions.fundamental.constant import CONSTANT
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.infinity import INFINITY
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.limit import LIMIT
from definit_db.data.field.mathematics.definitions.notations.term import TERM


class _AsymptoticBehavior(Definition):
    forms = (
        "asymptotic",
        "asymptotic growth",
        "asymptotically",
    )

    def _get_content(self) -> str:
        return f"""
The behavior of a {FUNCTION.key.get_reference()} as its {INPUT_DATA.key.get_reference("input")} approaches
{INFINITY.key.get_reference(phrase="infinity")} or some other {LIMIT.key.get_reference(phrase="limit")}. Asymptotic
behavior describes how a {FUNCTION.key.get_reference(phrase="function")} grows or behaves in the
{LIMIT.key.get_reference(phrase="limit")}, focusing on the dominant {TERM.key.get_reference(phrase="terms")} and
ignoring {LOWER_ORDER_TERM.key.get_reference(phrase="lower-order terms")} and
{CONSTANT_FACTOR.key.get_reference(phrase="constant factors")}.

---

For f(n) = 3n² + 5n + 7, the asymptotic behavior is dominated by the n² {TERM.key.get_reference()}: as n approaches
{INFINITY.key.get_reference(phrase="infinity")}, n² grows far faster than 5n and the {CONSTANT.key.get_reference()} 7,
so the {LOWER_ORDER_TERM.key.get_reference(phrase="lower-order terms")} can be ignored.
"""


ASYMPTOTIC_BEHAVIOR = _AsymptoticBehavior(
    key=DefinitionKey(
        name="asymptotic_behavior",
        field=FieldName.MATHEMATICS,
    )
)

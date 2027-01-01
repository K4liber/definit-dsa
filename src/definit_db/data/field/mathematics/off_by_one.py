from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.boundary import BOUNDARY
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.interval import INTERVAL
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.loop import LOOP
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _OffByOne(Definition):
    forms = ("off-by-one errors",)

    plain_mentions = (
        "based",
        "meant",
    )

    def _get_content(self) -> str:
        return f"""
A common error in {ALGORITHM.key.get_reference("algorithms")} where a {LOOP.key.get_reference()}
{ITERATION.key.get_reference(phrase="iterates")} one time too many or one time too few, or where an
{INDEX.key.get_reference()} is off by one position. This often occurs when using zero-based {INDEX.key.get_reference(phrase="indexing")} or when defining
{LOOP.key.get_reference(phrase="loop")} {BOUNDARY.key.get_reference(phrase="boundaries")} incorrectly. Off-by-one errors
can lead to incorrect {RESULT.key.get_reference(phrase="results")} or missing the first or last
{ITEM.key.get_reference(phrase="element")} of a
{SEQUENCE.key.get_reference(phrase="sequence")}.

---

A {LOOP.key.get_reference()} meant to visit every {ITEM.key.get_reference(phrase="element")} of
a 5-{ITEM.key.get_reference(phrase="element")} {SEQUENCE.key.get_reference(phrase="sequence")} uses the
{CONDITION.key.get_reference(phrase="condition")}
"i <= 5" instead of "i < 5". On its last {ITERATION.key.get_reference(phrase="pass")} the {INDEX.key.get_reference()}
"i" equals "5", which lies outside the valid {INTERVAL.key.get_reference(phrase="range")} of "0" to "4", causing an
off-by-one error.

:::question
For 5 {ITEM.key.get_reference(phrase="elements")} with {INDEX.key.get_reference(phrase="indices")} 0 through 4, does the {LOOP.key.get_reference(phrase="loop")} {CONDITION.key.get_reference(phrase="condition")} i < 5 visit every {ITEM.key.get_reference(phrase="element")} exactly once?
- A) Yes
- B) No, it runs once too many
- C) No, it runs once too few
- D) No, it never runs
Correct: A
:::
"""


OFF_BY_ONE = _OffByOne(
    DefinitionKey(name="off-by-one", field=FieldName.MATHEMATICS),
    aliases=["off-by-one error"],
)

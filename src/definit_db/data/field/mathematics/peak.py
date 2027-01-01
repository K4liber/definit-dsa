from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.adjacent import ADJACENT
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Peak(Definition):
    forms = ("peaks",)

    def _get_content(self) -> str:
        return f"""
A peak is an {ITEM.key.get_reference(phrase="element")} in a {SEQUENCE.key.get_reference(phrase="sequence")} whose value
is greater than or equal to the values of its {ADJACENT.key.get_reference(phrase="adjacent")}
{ITEM.key.get_reference(phrase="elements")}. A peak is often identified by an {INDEX.key.get_reference(phrase="index")};
the first and last {ITEM.key.get_reference(phrase="elements")} are compared only with the single {ADJACENT.key.get_reference(phrase="neighbor")} that exists.

---

For the {SEQUENCE.key.get_reference(phrase="sequence")} (1, 3, 2, 4, 4, 1):

  {INDEX.key.get_reference(phrase="index")}: 0  1  2  3  4  5
  value: 1  3  2  4  4  1

The {ITEM.key.get_reference(phrase="element")} at {INDEX.key.get_reference(phrase="index")} 1 (value 3) is a peak, since
it is greater than or equal to both {ADJACENT.key.get_reference(phrase="neighbors")} (1 and 2). The {ITEM.key.get_reference(phrase="elements")} at
{INDEX.key.get_reference(phrase="index")} 3 and {INDEX.key.get_reference(phrase="index")} 4 (both value 4) are also
peaks, since each is greater than or equal to its {ADJACENT.key.get_reference(phrase="neighbors")}, illustrating that equal
{ADJACENT.key.get_reference(phrase="adjacent")} values can both be peaks. The {ITEM.key.get_reference(phrase="element")}
at {INDEX.key.get_reference(phrase="index")} 0 (value 1) is not a peak because it is compared only to its single
existing {ADJACENT.key.get_reference(phrase="neighbor")} (3), which is greater. Likewise, the {ITEM.key.get_reference(phrase="element")} at
{INDEX.key.get_reference(phrase="index")} 5 (value 1) is not a peak.

:::question
In the {SEQUENCE.key.get_reference(phrase="sequence")} (2, 5, 4, 6, 1), which {ITEM.key.get_reference(phrase="element")} is a peak?
- A) The {ITEM.key.get_reference(phrase="element")} at {INDEX.key.get_reference(phrase="index")} 0 (value 2)
- B) The {ITEM.key.get_reference(phrase="element")} at {INDEX.key.get_reference(phrase="index")} 1 (value 5)
- C) The {ITEM.key.get_reference(phrase="element")} at {INDEX.key.get_reference(phrase="index")} 2 (value 4)
- D) The {ITEM.key.get_reference(phrase="element")} at {INDEX.key.get_reference(phrase="index")} 4 (value 1)
Correct: B
:::
"""


PEAK = _Peak(
    key=DefinitionKey(
        name="peak",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["peak element", "local maximum"],
)

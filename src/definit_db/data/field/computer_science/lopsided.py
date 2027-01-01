from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.mathematics.distribution import DISTRIBUTION


class _Lopsided(Definition):
    plain_mentions = (
        "computer",
        "refers",
    )

    def _get_content(self) -> str:
        return f"""
A situation where something is unbalanced or heavily skewed toward one side.

In computer science, it often refers to a {DATA_STRUCTURE.key.get_reference(phrase="data structure")} or workload
whose shape or {DISTRIBUTION.key.get_reference(phrase="distribution")} is highly uneven.

---

A bookshelf with every book pushed to one end is lopsided: one side may carry a long row of
books while the other side is nearly empty, so the
shelf leans heavily toward one side
rather than spreading its load evenly.

:::question
One group has 1,000 values while other groups have one each. Which option best classifies this {DISTRIBUTION.key.get_reference(phrase="distribution")}?
- A) A tidy shelf
- B) A {DATA_STRUCTURE.key.get_reference(phrase="data structure")} or workload whose shape or {DISTRIBUTION.key.get_reference(phrase="distribution")} is highly uneven
- C) A straight shelf
- D) A heavy shelf
Correct: B
:::
"""


LOPSIDED = _Lopsided(
    key=DefinitionKey(
        name="lopsided",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["skewed", "unbalanced"],
)

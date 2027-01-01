from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.mathematics.set import SET


class _Dataset(Definition):
    forms = ("data sets", "datasets")

    plain_mentions = (
        "performance",
        "testing",
    )

    def _get_content(self) -> str:
        return f"""
A {SET.key.get_reference(phrase="set")} of {DATA.key.get_reference(phrase="data")}, 
typically organized into rows and columns or grouped as examples for analysis or testing.

---

A group of 100 rows, each containing a student's exam scores across five subjects, is a dataset: it is a
{SET.key.get_reference(phrase="set")} of {DATA.key.get_reference(phrase="data")} records that can be analyzed to study
student performance.

:::question
What is a dataset?
- A) A single value
- B) A {SET.key.get_reference(phrase="set")} of {DATA.key.get_reference(phrase="data")}, typically organized into rows and columns or grouped as examples
- C) A single document
- D) A written contract
Correct: B
:::
"""


DATASET = _Dataset(
    key=DefinitionKey(
        name="dataset",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("data set",),
)

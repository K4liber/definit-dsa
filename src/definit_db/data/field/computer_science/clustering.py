from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.dataset import DATASET
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.partitioning import PARTITIONING
from definit_db.data.field.mathematics.result import RESULT


class _Clustering(Definition):
    forms = (
        "cluster",
        "clusters",
    )

    def _get_content(self) -> str:
        return f"""
The task of {PARTITIONING.key.get_reference(phrase="partitioning")} a {DATASET.key.get_reference(phrase="dataset")} into
multiple groups (clusters) such that {ITEM.key.get_reference(phrase="items")} in the same cluster are more similar to
each other than to {ITEM.key.get_reference(phrase="items")} in other
clusters.

The {RESULT.key.get_reference(phrase="resulting")} clusters can be assigned a {LABEL.key.get_reference(phrase="label")} 
(e.g., a cluster id) for downstream use.

Clustering {ALGORITHM.key.get_reference(phrase="algorithms")} typically learn structure from {LABEL.key.get_reference(phrase="unlabeled")} 
{DATA.key.get_reference(phrase="data")}.

---

Given a {DATASET.key.get_reference(phrase="dataset")} of customers each described by their monthly spending, a
clustering {ALGORITHM.key.get_reference(phrase="algorithm")} might form three groups: low spenders, medium spenders, and
high spenders. Customers within a single group have similar spending amounts, while customers in different groups differ
noticeably. Each group can then be assigned a {LABEL.key.get_reference(phrase="label")} such as "low", "medium", or
"high" for later use.

:::question
What is the goal of clustering?
- A) A numerical summary
- B) {PARTITIONING.key.get_reference(phrase="Partitioning")} a {DATASET.key.get_reference(phrase="dataset")} into groups such that {ITEM.key.get_reference(phrase="items")} in the same cluster are more similar to each other than to {ITEM.key.get_reference(phrase="items")} in other clusters
- C) {LABEL.key.get_reference(phrase="Labeling")} every {ITEM.key.get_reference(phrase="item")} by hand
- D) Removing duplicates
Correct: B
:::
"""


CLUSTERING = _Clustering(
    key=DefinitionKey(
        name="clustering",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("cluster analysis",),
)

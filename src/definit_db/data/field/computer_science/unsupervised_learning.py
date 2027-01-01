from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.clustering import CLUSTERING
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.dataset import DATASET
from definit_db.data.field.computer_science.machine_learning import MACHINE_LEARNING
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.output import OUTPUT


class _UnsupervisedLearning(Definition):
    def _get_content(self) -> str:
        return f"""
Unsupervised learning is the part of
{MACHINE_LEARNING.key.get_reference(phrase="machine learning")} in which a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} is {TRAINING.key.get_reference(phrase="trained")} on a
{DATASET.key.get_reference()} that has no {LABEL.key.get_reference(phrase="labels")}. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is not told which
{OUTPUT.key.get_reference(phrase="output")} to produce. It looks for structure
in the {DATA.key.get_reference()} on its own, for example for groups of similar examples, as in
{CLUSTERING.key.get_reference()}. The structure that is found can then be used to describe the
{DATA.key.get_reference(phrase="data")} or to {LABEL.key.get_reference(phrase="label")}
new examples.

---

Customers of a shop are described only by how much they spend each month. No {LABEL.key.get_reference(phrase="label")}
is given. An unsupervised learning {ALGORITHM.key.get_reference(phrase="algorithm")} finds three groups of customers:
those who spend little, a medium amount, and a lot. The groups were not defined in advance. They come from the
{DATA.key.get_reference(phrase="data")}, and the shop can
give each group a name.

:::question
Customer records have no {LABEL.key.get_reference(phrase="labels")}, and an {ALGORITHM.key.get_reference(phrase="algorithm")} finds groups with similar spending. Which option describes what the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} looks for?
- A) {LABEL.key.get_reference(phrase="Labels")} in the {DATA.key.get_reference(phrase="data")}
- B) The {ALGORITHM.key.get_reference(phrase="algorithm")}'s {OUTPUT.key.get_reference(phrase="output")}
- C) Structure in the {DATA.key.get_reference(phrase="data")} on its own, for example groups of similar examples as in {CLUSTERING.key.get_reference(phrase="clustering")}
- D) A teacher
Correct: C
:::
"""


UNSUPERVISED_LEARNING = _UnsupervisedLearning(
    key=DefinitionKey(
        name="unsupervised learning",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("unsupervised machine learning",),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.noise_in_data import NOISE_IN_DATA
from definit_db.data.field.computer_science.training_data import TRAINING_DATA
from definit_db.data.field.computer_science.underfitting import UNDERFITTING
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.result import RESULT


class _Overfitting(Definition):
    forms = ("overfit",)
    plain_mentions = (
        "called",
        "condition",
    )

    def _get_content(self) -> str:
        return f"""
Overfitting is the situation in which a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} fits the examples of its
{TRAINING_DATA.key.get_reference(phrase="training data")} so closely that it also captures their
{RANDOMNESS.key.get_reference(phrase="random")} details, which
are called {NOISE_IN_DATA.key.get_reference(phrase="noise")}, instead of the general pattern. An overfit
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
gives good {RESULT.key.get_reference(phrase="results")} on the
{TRAINING_DATA.key.get_reference(phrase="training data")} and poor {RESULT.key.get_reference(phrase="results")} on new
{DATA.key.get_reference(phrase="data")}. The
opposite, {UNDERFITTING.key.get_reference(phrase="underfitting")}, is a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that is too simple to capture
the pattern even in the {TRAINING_DATA.key.get_reference(phrase="training data")}.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} predicts house prices from 10 examples. One of the houses
was unusually cheap because it was in poor condition. An overfit
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} learns all 10 prices by heart, including this one, and it
predicts a low price for every house of the same size. A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that
is not overfit captures only the general trend, that the price grows with the size of the house, and it predicts the
price of a new house better.

:::question
A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} gets 100% on previous examples but 60% on new {DATA.key.get_reference(phrase="data")}. Which option best classifies this behavior?
- A) It gives good {RESULT.key.get_reference(phrase="results")} on {TRAINING_DATA.key.get_reference(phrase="training data")} and poor {RESULT.key.get_reference(phrase="results")} on new {DATA.key.get_reference(phrase="data")}
- B) It gives poor {RESULT.key.get_reference(phrase="results")} everywhere
- C) It refuses to answer
- D) It has no {TRAINING_DATA.key.get_reference(phrase="training data")}
Correct: A
:::
"""


OVERFITTING = _Overfitting(
    key=DefinitionKey(
        name="overfitting",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

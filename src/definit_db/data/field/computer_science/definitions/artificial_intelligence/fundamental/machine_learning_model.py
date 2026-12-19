from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning import (
    MACHINE_LEARNING,
)
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.computer_science.definitions.fundamental.dataset import DATASET
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.computation.computation import COMPUTATION
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER


class _MachineLearningModel(Definition):
    def _get_content(self) -> str:
        return f"""
A machine learning model is a {FUNCTION.key.get_reference()} that turns {INPUT_DATA.key.get_reference(phrase="input")}
{DATA.key.get_reference()} into a prediction, and whose behavior comes from examples instead of being written by hand.
It is what a {MACHINE_LEARNING.key.get_reference(phrase="machine learning")}
{ALGORITHM.key.get_reference(phrase="algorithm")} produces from a
{DATASET.key.get_reference()}: the patterns found in the examples are stored inside the model as
{NUMBER.key.get_reference(phrase="numbers")}, and running
the model on new {INPUT_DATA.key.get_reference(phrase="input")} is a {COMPUTATION.key.get_reference()} that returns its
prediction.

---

A model that predicts house prices takes as {INPUT_DATA.key.get_reference(phrase="input")} the size of a house and
returns a price. The {NUMBER.key.get_reference(phrase="numbers")} inside the model are not written by a programmer;
they come from examples of previously
sold houses. The finished model can then be run on a house that was not among the examples, to get a prediction for it.
"""


MACHINE_LEARNING_MODEL = _MachineLearningModel(
    key=DefinitionKey(
        name="machine learning model",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("model", "ML model"),
)

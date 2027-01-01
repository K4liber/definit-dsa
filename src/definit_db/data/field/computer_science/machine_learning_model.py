from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.randomness import RANDOMNESS


class _MachineLearningModel(Definition):
    forms = (
        "machine learning models",
        "models",
        "modeled",
    )

    def _get_content(self) -> str:
        return f"""
A machine learning model is a {FUNCTION.key.get_reference()} that turns {INPUT_DATA.key.get_reference(phrase="input")}
{DATA.key.get_reference()} into a prediction, and whose behavior comes from examples instead of being written by hand:
the patterns found in the examples are {STORAGE.key.get_reference(phrase="stored")} inside the model as
numbers, and running
the model on new {INPUT_DATA.key.get_reference(phrase="input")} is a {COMPUTATION.key.get_reference()} that returns its
prediction.

---

A model that predicts house prices takes as {INPUT_DATA.key.get_reference(phrase="input")} the size of a house and
returns a price. The numbers inside the model are not written by a programmer;
they come from examples of previously
sold houses. The finished model can then be run on a house that was not among the examples, to get a prediction for it.

:::question
A price model's internal numbers change after many examples, then remain fixed for new houses. Which option explains where the numbers came from?
- A) They are written by a programmer
- B) They are {RANDOMNESS.key.get_reference(phrase="random")} and never change
- C) They come from the {INPUT_DATA.key.get_reference(phrase="input")} only
- D) They are learned from examples, {STORAGE.key.get_reference(phrase="storing")} the patterns found in them
Correct: D
:::
"""


MACHINE_LEARNING_MODEL = _MachineLearningModel(
    key=DefinitionKey(
        name="machine learning model",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("model", "ML model"),
)

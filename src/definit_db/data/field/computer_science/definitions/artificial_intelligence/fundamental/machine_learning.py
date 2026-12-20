from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.artificial_intelligence import (
    ARTIFICIAL_INTELLIGENCE,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.fundamental.computer import COMPUTER
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.computer_science.definitions.fundamental.dataset import DATASET
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.notations.label import LABEL


class _MachineLearning(Definition):
    def _get_content(self) -> str:
        return f"""
Machine learning (ML) is the part of {ARTIFICIAL_INTELLIGENCE.key.get_reference(phrase="artificial intelligence")} in
which {COMPUTER.key.get_reference(phrase="computer")} {PROGRAM.key.get_reference(phrase="programs")} improve at a
task by learning patterns from
{DATA.key.get_reference()}, instead of following only rules that a programmer wrote for every case. A machine learning
{ALGORITHM.key.get_reference()} is run on a {DATASET.key.get_reference()} of examples, and it produces a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that uses
the patterns found in these examples to make predictions or decisions on new, unseen
{DATA.key.get_reference(phrase="data")}.

---

To recognize spam, a machine learning {ALGORITHM.key.get_reference(phrase="algorithm")} is given a
{DATASET.key.get_reference(phrase="dataset")} of 10,000 emails, each {LABEL.key.get_reference(phrase="labeled")} "spam"
or "not spam". The {ALGORITHM.key.get_reference(phrase="algorithm")} learns which words and patterns are more common in
spam emails. When a new email arrives, the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} uses the learned
patterns to predict the
{LABEL.key.get_reference(phrase="label")} of the email, although nobody wrote explicit rules for it.
"""


MACHINE_LEARNING = _MachineLearning(
    key=DefinitionKey(
        name="machine learning",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("ML",),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.computer_science.definitions.fundamental.software_system import SOFTWARE_SYSTEM
from definit_db.data.field.computer_science.definitions.fundamental.test import TEST
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.metric import METRIC
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT
from definit_db.data.field.mathematics.definitions.fundamental.set import SET
from definit_db.data.field.mathematics.definitions.notations.label import LABEL


class _Evaluation(Definition):
    forms = ("evaluations",)

    plain_mentions = (
        "measuring",
        "process",
        "settings",
    )

    def _get_content(self) -> str:
        return f"""
Evaluation is the process of measuring how well a {LANGUAGE_MODEL.key.get_reference(phrase="language model")}, or a
{SOFTWARE_SYSTEM.key.get_reference(phrase="software system")} that is built on one, performs the tasks that it was built
for. It is a {TEST.key.get_reference()}: the system is run on a {SET.key.get_reference()} of
{INPUT_DATA.key.get_reference(phrase="inputs")}, and its {OUTPUT.key.get_reference(phrase="outputs")} are compared
with the expected {RESULT.key.get_reference(phrase="results")}. The {RESULT.key.get_reference(phrase="result")} of
the evaluation is expressed with {METRIC.key.get_reference(phrase="metrics")}, such as the percentage of correct
answers. Because the {OUTPUT.key.get_reference(phrase="output")} of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} changes with every change
of the {PROMPT.key.get_reference()}, of the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}, or of its
settings, the evaluation is repeated after every change.

---

A team builds a system that classifies reviews as positive, negative, or neutral. To evaluate it, they run it on 1,000
reviews with known {LABEL.key.get_reference(phrase="labels")}. The system gives the correct
{LABEL.key.get_reference(phrase="label")} for 920 of them, so the {METRIC.key.get_reference(phrase="metric")} accuracy
is 92 percent. After a change of the {PROMPT.key.get_reference(phrase="prompt")}, the evaluation runs again. The
accuracy drops to 90 percent, so the change is reverted.
"""


EVALUATION = _Evaluation(
    key=DefinitionKey(
        name="evaluation",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("eval", "evals", "LLM evaluation"),
)

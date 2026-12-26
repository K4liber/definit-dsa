from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.evaluation.eval_dataset import (
    EVAL_DATASET,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.evaluation.evaluation import EVALUATION
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.fundamental.code import CODE
from definit_db.data.field.computer_science.definitions.fundamental.dataset import DATASET
from definit_db.data.field.computer_science.definitions.fundamental.test import TEST
from definit_db.data.field.mathematics.definitions.fundamental.metric import METRIC


class _Benchmark(Definition):
    plain_mentions = (
        "application",
        "measured",
        "measures",
        "performance",
    )

    def _get_content(self) -> str:
        return f"""
A benchmark is a standard {TEST.key.get_reference()} that is used to compare different
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning models")} or systems with each other. It has a fixed
{DATASET.key.get_reference()} and a fixed way of scoring, and every
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is {TEST.key.get_reference(phrase="tested")} in the same way. This makes it possible to rank
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="models")} with the {METRIC.key.get_reference(phrase="metrics")} of the
benchmark, for example on knowledge, reasoning, or writing {CODE.key.get_reference()}. A benchmark measures the
performance on its own tasks. A high score does not guarantee that a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} performs well on a specific application. That is measured
with an {EVALUATION.key.get_reference(phrase="evaluation")} on an
{EVAL_DATASET.key.get_reference(phrase="eval dataset")}.

---

A benchmark for general knowledge contains 500 questions from school subjects, each with one correct answer. A
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that answers 430 of them correctly gets a score of 86
percent. A second {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} gets 79 percent. On this benchmark, the
first {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} ranks higher, although a second benchmark about
{CODE.key.get_reference(phrase="code")} may rank the two {MACHINE_LEARNING_MODEL.key.get_reference(phrase="models")} the
other way around.
"""


BENCHMARK = _Benchmark(
    key=DefinitionKey(
        name="benchmark",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("model benchmark", "LLM benchmark"),
)

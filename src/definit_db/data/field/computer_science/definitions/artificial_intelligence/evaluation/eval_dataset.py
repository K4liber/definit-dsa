from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.evaluation.evaluation import EVALUATION
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.computer_science.definitions.fundamental.dataset import DATASET
from definit_db.data.field.computer_science.definitions.fundamental.test_case import TEST_CASE
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT
from definit_db.data.field.mathematics.definitions.fundamental.set import SET


class _EvalDataset(Definition):
    plain_mentions = ("product",)

    def _get_content(self) -> str:
        return f"""
An eval dataset is a {DATASET.key.get_reference()} that is used for an
{EVALUATION.key.get_reference(phrase="evaluation")} of a {LANGUAGE_MODEL.key.get_reference(phrase="language model")}
system: a {SET.key.get_reference()} of {INPUT_DATA.key.get_reference(phrase="inputs")}, together with the expected
{RESULT.key.get_reference(phrase="results")}. Each entry of an eval dataset is a
{TEST_CASE.key.get_reference(phrase="test case")}. The
{INPUT_DATA.key.get_reference(phrase="inputs")} are representative of the real use of the system, and each of them is
fixed, so that every run of the {EVALUATION.key.get_reference(phrase="evaluation")} uses the same cases and the
{RESULT.key.get_reference(phrase="results")}
of different runs can be compared. An eval dataset is usually created by hand from real examples, and it grows with
every failure that is
found.

---

For a system that answers questions about a product, the eval dataset contains 200 questions. Each
entry consists of a question, the expected answer, and the document that contains the answer. Every
time the {PROMPT.key.get_reference(phrase="prompt")} or the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} changes, all 200 questions are answered again and
compared with the
expected answers.
"""


EVAL_DATASET = _EvalDataset(
    key=DefinitionKey(
        name="eval dataset",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("evaluation dataset", "eval set"),
)

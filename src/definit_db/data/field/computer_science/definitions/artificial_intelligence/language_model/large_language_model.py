from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.deep_learning import (
    DEEP_LEARNING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.model_parameter import (
    MODEL_PARAMETER,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.neural_network_architecture import (
    NEURAL_NETWORK_ARCHITECTURE,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.transformer import (
    TRANSFORMER,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.computer_science.definitions.fundamental.dataset import DATASET
from definit_db.data.field.mathematics.definitions.fundamental.instruction import INSTRUCTION


class _LargeLanguageModel(Definition):
    forms = ("large language models",)

    plain_mentions = (
        "based",
        "scale",
    )

    def _get_content(self) -> str:
        return f"""
A large language model is a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} that has a very large
number of {MODEL_PARAMETER.key.get_reference(phrase="parameters")} and was
{TRAINING.key.get_reference(phrase="trained")} on a massive {DATASET.key.get_reference()} of text. An LLM is usually a
{DEEP_LEARNING.key.get_reference(phrase="deep learning")} {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
based on the {TRANSFORMER.key.get_reference()}
{NEURAL_NETWORK_ARCHITECTURE.key.get_reference(phrase="architecture")}. Because of its scale, a single LLM can
perform many different language tasks, and it can be given a new
task with an {INSTRUCTION.key.get_reference()} written in natural language, instead of being built for one fixed task.

---

The same LLM can be asked to `Summarize this article`, to `Translate this email into German`, or to
`Write a poem about the sea`, and it produces a suitable answer for each of these tasks. No part of the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} was
changed between the tasks; only the {INSTRUCTION.key.get_reference(phrase="instruction")} in the
{PROMPT.key.get_reference(phrase="prompt")} differs.
"""


LARGE_LANGUAGE_MODEL = _LargeLanguageModel(
    key=DefinitionKey(
        name="large language model",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("LLM",),
)

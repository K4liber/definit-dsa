from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.chain_of_thought import (
    CHAIN_OF_THOUGHT,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.large_language_model import (
    LARGE_LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.completion import COMPLETION
from definit_db.data.field.computer_science.definitions.fundamental.code import CODE
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT
from definit_db.data.field.mathematics.definitions.problem.problem import PROBLEM


class _ReasoningModel(Definition):
    def _get_content(self) -> str:
        return f"""
A reasoning model is a
{LARGE_LANGUAGE_MODEL.key.get_reference(phrase="large language model")} that is
{TRAINING.key.get_reference(phrase="trained")} to produce a long
{CHAIN_OF_THOUGHT.key.get_reference(phrase="chain-of-thought")} before its final answer. It spends more
{TOKEN.key.get_reference(phrase="tokens")} on thinking about a difficult {PROBLEM.key.get_reference()}, which makes
every request slower and more expensive, but gives better {RESULT.key.get_reference(phrase="results")} on tasks such
as mathematics, writing
{CODE.key.get_reference()}, and {PROBLEM.key.get_reference(phrase="problems")} with several steps. The
{CHAIN_OF_THOUGHT.key.get_reference(phrase="chain of thought")} is usually produced in a separate part of the
{COMPLETION.key.get_reference()}, which can be hidden
from the user.

---

Asked to place five meetings into one day without overlaps, a regular
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} may give a schedule in which
two meetings overlap. A reasoning model first writes down the possible time slots and checks them against
each other. Only then it gives the final schedule, in which no two meetings overlap.
"""


REASONING_MODEL = _ReasoningModel(
    key=DefinitionKey(
        name="reasoning model",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("reasoning LLM", "thinking model"),
)

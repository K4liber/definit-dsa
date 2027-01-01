from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.chain_of_thought import CHAIN_OF_THOUGHT
from definit_db.data.field.computer_science.code import CODE
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.large_language_model import LARGE_LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.result import RESULT


class _ReasoningModel(Definition):
    def _get_content(self) -> str:
        return f"""
A reasoning model is a
{LARGE_LANGUAGE_MODEL.key.get_reference(phrase="large language model")} that is
{TRAINING.key.get_reference(phrase="trained")} to produce a long
{CHAIN_OF_THOUGHT.key.get_reference(phrase="chain-of-thought")} before its final answer. It can spend more
{TOKEN.key.get_reference(phrase="tokens")} on thinking about a difficult {PROBLEM.key.get_reference()}, which can give better
{RESULT.key.get_reference(phrase="results")} on tasks such as mathematics, writing {CODE.key.get_reference()}, and
{PROBLEM.key.get_reference(phrase="problems")} with several steps, but usually makes requests slower and more expensive.
Not every request gets better {RESULT.key.get_reference(phrase="results")}. The
{CHAIN_OF_THOUGHT.key.get_reference(phrase="chain of thought")} is usually produced in a separate part of the
{COMPLETION.key.get_reference()}, which can be hidden
from the user.

---

Asked to place five meetings into one day without overlaps, a regular
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} may give a schedule in which
two meetings overlap. A reasoning model first writes down the possible time slots and checks them against
each other. Only then it gives the final schedule, in which no two meetings overlap.

:::question
A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} produces a long chain before its final answer and can give better answers on difficult tasks. Which option describes the cost?
- A) It can give better {RESULT.key.get_reference(phrase="results")} but usually makes requests slower and more expensive because it produces a long {CHAIN_OF_THOUGHT.key.get_reference(phrase="chain-of-thought")} before the final answer
- B) Faster but worse
- C) Cheaper but no answers
- D) Nothing
Correct: A
:::
"""


REASONING_MODEL = _ReasoningModel(
    key=DefinitionKey(
        name="reasoning model",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("reasoning LLM", "thinking model"),
)

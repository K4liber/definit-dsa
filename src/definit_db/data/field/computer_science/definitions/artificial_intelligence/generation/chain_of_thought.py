from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.completion import COMPLETION
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.problem.problem import PROBLEM


class _ChainOfThought(Definition):
    def _get_content(self) -> str:
        return f"""
Chain-of-thought is the text in which a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} works through a
{PROBLEM.key.get_reference()} step by step before it
states the final answer. The intermediate steps let the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
use additional {TOKEN.key.get_reference(phrase="tokens")}
on the {PROBLEM.key.get_reference(phrase="problem")}, and they often lead to more correct answers on
{PROBLEM.key.get_reference(phrase="problems")} that need several steps, such as arithmetic or logic. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} can
produce a chain of thought on its own, or it can be asked to do so in the {PROMPT.key.get_reference()}.

---

Asked `A bakery made 24 loaves of bread. It sold half of them in the morning and 5 more in the afternoon.
How many loaves are left?`, a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that answers directly may
give a wrong {NUMBER.key.get_reference(phrase="number")}. With a chain of thought,
the {COMPLETION.key.get_reference()} contains the steps: `Half of 24 is 12 loaves sold in the morning. In the
afternoon 5 more are sold: 12 + 5 = 17. 24 - 17 = 7`. The final answer, 7 loaves, follows from the steps.
"""


CHAIN_OF_THOUGHT = _ChainOfThought(
    key=DefinitionKey(
        name="chain-of-thought",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("chain of thought", "CoT"),
)

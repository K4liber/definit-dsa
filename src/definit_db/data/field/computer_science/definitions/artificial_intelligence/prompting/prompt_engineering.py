from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.few_shot_prompting import (
    FEW_SHOT_PROMPTING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.computer_science.definitions.fundamental.test import TEST
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.instruction import INSTRUCTION
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT


class _PromptEngineering(Definition):
    def _get_content(self) -> str:
        return f"""
Prompt engineering is the practice of designing and improving {PROMPT.key.get_reference(phrase="prompts")} so that a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} produces the
{OUTPUT.key.get_reference(phrase="output")} that is wanted for a task. It covers the wording and the
{ORDER.key.get_reference(phrase="order")} of the
{INSTRUCTION.key.get_reference(phrase="instructions")}, the use of
{PROMPT.key.get_reference(phrase="prompts")} with placeholders that are filled in for each request, and the addition
of examples as in
{FEW_SHOT_PROMPTING.key.get_reference(phrase="few-shot prompting")}. Prompt engineering does not change the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}:
improvements come from trying the {PROMPT.key.get_reference(phrase="prompt")} on real
{INPUT_DATA.key.get_reference(phrase="inputs")}, looking at the {RESULT.key.get_reference(phrase="results")}, and
adjusting the
{PROMPT.key.get_reference(phrase="prompt")}.

---

A team wants a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} to extract the names of people from
emails. The first
{PROMPT.key.get_reference(phrase="prompt")}, `Find names.`, returns whole sentences. After
{TEST.key.get_reference(phrase="testing")} it on real emails, the team changes it to a
{PROMPT.key.get_reference(phrase="prompt")} with a placeholder:
`List every name of a person found in the email below, one name per line. If there is none, write None. Email: {{email}}`.
The wording is adjusted until the {OUTPUT.key.get_reference(phrase="output")} has the expected format for all the
{TEST.key.get_reference(phrase="test")}
emails.
"""


PROMPT_ENGINEERING = _PromptEngineering(
    key=DefinitionKey(
        name="prompt engineering",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("prompt design",),
)

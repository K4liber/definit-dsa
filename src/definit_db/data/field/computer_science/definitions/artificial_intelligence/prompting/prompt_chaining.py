from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.completion import COMPLETION
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT


class _PromptChaining(Definition):
    def _get_content(self) -> str:
        return f"""
Prompt chaining is a technique in which a task is split into several steps. Each step is a separate
{PROMPT.key.get_reference()} to a {LANGUAGE_MODEL.key.get_reference(phrase="language model")}, and the
{COMPLETION.key.get_reference()} of one step becomes a part of the {PROMPT.key.get_reference(phrase="prompt")} of the
next step. Each {PROMPT.key.get_reference(phrase="prompt")} has one small task, which is easier to write and to check
than one {PROMPT.key.get_reference(phrase="prompt")} for the whole task. Between the steps, the
{PROGRAM.key.get_reference()} that runs the chain can check the {RESULT.key.get_reference(phrase="result")} and
decide what the next step is.

---

To turn a meeting transcript into a summary email, the first {PROMPT.key.get_reference(phrase="prompt")} extracts the
decisions from the transcript. The second {PROMPT.key.get_reference(phrase="prompt")} takes the extracted decisions and
writes the email. The third {PROMPT.key.get_reference(phrase="prompt")} checks the email for decisions that are missing.
Each {PROMPT.key.get_reference(phrase="prompt")} does one thing, and the
{COMPLETION.key.get_reference(phrase="completion")} of the previous {PROMPT.key.get_reference(phrase="prompt")} is the
{INPUT_DATA.key.get_reference(phrase="input")} of the next one.
"""


PROMPT_CHAINING = _PromptChaining(
    key=DefinitionKey(
        name="prompt chaining",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("prompt chain", "chain of prompts"),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.zero_shot_prompting import (
    ZERO_SHOT_PROMPTING,
)
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA


class _FewShotPrompting(Definition):
    def _get_content(self) -> str:
        return f"""
Few-shot prompting is asking a language model to perform a task by including in the
{PROMPT.key.get_reference()} a small number of examples of the task, each with its correct completion. The
examples show the model the expected format and the way of reasoning, and the model follows their pattern
for the new {INPUT_DATA.key.get_reference(phrase="input")}. As in
{ZERO_SHOT_PROMPTING.key.get_reference(phrase="zero-shot prompting")}, no training is needed, but every
example occupies {TOKEN.key.get_reference(phrase="tokens")} in the context.

---

The {PROMPT.key.get_reference(phrase="prompt")} contains two completed
examples: `Review: I love it. Sentiment: positive` and `Review: It broke on day one. Sentiment: negative`. It ends with
the new {INPUT_DATA.key.get_reference(phrase="input")} `Review: The best purchase I have ever made. Sentiment:`. The
model continues with `positive`, copying the format of the examples, a sentiment after the word `Sentiment:`, instead of
answering in a full sentence.
"""


FEW_SHOT_PROMPTING = _FewShotPrompting(
    key=DefinitionKey(
        name="few-shot prompting",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("few-shot",),
)

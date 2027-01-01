from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.computer_science.zero_shot_prompting import ZERO_SHOT_PROMPTING
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION


class _FewShotPrompting(Definition):
    def _get_content(self) -> str:
        return f"""
Few-shot prompting is asking a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} to perform a task by
including in the
{PROMPT.key.get_reference()} a small number of examples of the task, each with
its correct {COMPLETION.key.get_reference(phrase="completion")}. The
examples show the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} the expected format and the way of
reasoning, and the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} follows their pattern
for the new {INPUT_DATA.key.get_reference(phrase="input")}. As in
{ZERO_SHOT_PROMPTING.key.get_reference(phrase="zero-shot prompting")}, no
{TRAINING.key.get_reference(phrase="training")} is needed, but every
example occupies {TOKEN.key.get_reference(phrase="tokens")} in the {CONTEXT.key.get_reference(phrase="context")}.

---

The {PROMPT.key.get_reference(phrase="prompt")} contains two completed
examples: `Review: I love it. Sentiment: positive` and `Review: It broke on day one. Sentiment: negative`. It ends with
the new {INPUT_DATA.key.get_reference(phrase="input")} `Review: The best purchase I have ever made. Sentiment:`. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} continues with `positive`, copying the format of the
examples, a sentiment after the word `Sentiment:`, instead of
answering in a full sentence.

:::question
A {PROMPT.key.get_reference(phrase="prompt")} contains one completed example before a new {INPUT_DATA.key.get_reference(phrase="input")}. Which option best classifies this {PROMPT.key.get_reference(phrase="prompt")}?
- A) A small number of examples of the task, each with its correct {COMPLETION.key.get_reference(phrase="completion")}
- B) No {INSTRUCTION.key.get_reference(phrase="instruction")}
- C) The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}'s size
- D) A new language
Correct: A
:::
"""


FEW_SHOT_PROMPTING = _FewShotPrompting(
    key=DefinitionKey(
        name="few-shot prompting",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("few-shot",),
)

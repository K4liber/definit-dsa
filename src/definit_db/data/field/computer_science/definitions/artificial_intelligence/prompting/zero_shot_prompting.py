from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.completion import COMPLETION
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.mathematics.definitions.fundamental.instruction import INSTRUCTION


class _ZeroShotPrompting(Definition):
    def _get_content(self) -> str:
        return f"""
Zero-shot prompting is asking a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} to perform a task
without giving it any example of the task. The
{PROMPT.key.get_reference()} contains only the {INSTRUCTION.key.get_reference()}, and the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} has to work out from
this {INSTRUCTION.key.get_reference(phrase="instruction")} alone what a good
{COMPLETION.key.get_reference(phrase="completion")} looks like. It is the simplest
way to use a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} for a new task: it needs no preparation
besides writing the
{INSTRUCTION.key.get_reference(phrase="instruction")}, and the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is
not changed.

---

The
{PROMPT.key.get_reference(phrase="prompt")} `Classify this review as positive or negative: The battery lasts forever.`
asks for the sentiment of a review without showing a single classified review. The
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} answers `positive`, relying
only on the {INSTRUCTION.key.get_reference(phrase="instruction")} and on what it learned during
{TRAINING.key.get_reference()}. No examples were added to the {PROMPT.key.get_reference(phrase="prompt")}, and the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
was not adapted to the task.
"""


ZERO_SHOT_PROMPTING = _ZeroShotPrompting(
    key=DefinitionKey(
        name="zero-shot prompting",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("zero-shot",),
)

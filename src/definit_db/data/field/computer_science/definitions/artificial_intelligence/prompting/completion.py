from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.text_generation import (
    TEXT_GENERATION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT


class _Completion(Definition):
    def _get_content(self) -> str:
        return f"""
A completion is the {OUTPUT.key.get_reference(phrase="output")} text that
{TEXT_GENERATION.key.get_reference(phrase="text generation")} produces for a
given {PROMPT.key.get_reference()}. It is the part of the {CONTEXT.key.get_reference(phrase="context")} that was
written by the {LANGUAGE_MODEL.key.get_reference(phrase="language model")}, as opposed
to the part that was given as {INPUT_DATA.key.get_reference(phrase="input")}. The length of a completion is measured
in {TOKEN.key.get_reference(phrase="tokens")}.

---

For the {PROMPT.key.get_reference(phrase="prompt")} `The capital of France is`, the completion may
be ` Paris, a city known for the Eiffel Tower`. Everything after the {PROMPT.key.get_reference(phrase="prompt")} is the
completion. The same {PROMPT.key.get_reference(phrase="prompt")} can lead to different completions, depending on the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} and on how each next
{TOKEN.key.get_reference(phrase="token")} is selected.
"""


COMPLETION = _Completion(
    key=DefinitionKey(
        name="completion",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("text completion",),
)

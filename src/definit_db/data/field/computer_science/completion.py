from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT


class _Completion(Definition):
    forms = ("completions",)

    plain_mentions = ("measured",)

    def _get_content(self) -> str:
        return f"""
A completion is the {OUTPUT.key.get_reference(phrase="output")} text that is produced for a
given {INPUT_DATA.key.get_reference(phrase="input")}. It is the text that was
written by the {LANGUAGE_MODEL.key.get_reference(phrase="language model")}, as opposed
to the {INPUT_DATA.key.get_reference(phrase="input")} that was given to it. The length of a completion is measured
in {TOKEN.key.get_reference(phrase="tokens")}.

---

For the {INPUT_DATA.key.get_reference(phrase="input")} `The capital of France is`, the completion may
be ` Paris, a city known for the Eiffel Tower`. Everything after the {INPUT_DATA.key.get_reference(phrase="input")} is the
completion. The same {INPUT_DATA.key.get_reference(phrase="input")} can lead to different completions, depending on the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} and on how each next
{TOKEN.key.get_reference(phrase="token")} is selected.

:::question
In this example, what is the completion?
- A) `The capital of France is`
- B) The whole text
- C) Everything after the {INPUT_DATA.key.get_reference(phrase="input")}: ` Paris, a city known for the Eiffel Tower`
- D) The {INPUT_DATA.key.get_reference(phrase="input")}
Correct: C
:::
"""


COMPLETION = _Completion(
    key=DefinitionKey(
        name="completion",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("text completion",),
)

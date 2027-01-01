from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.text_generation import TEXT_GENERATION
from definit_db.data.field.computer_science.token import TOKEN


class _Streaming(Definition):
    forms = (
        "stream",
        "streams",
    )

    def _get_content(self) -> str:
        return f"""
Streaming is a way of delivering the {COMPLETION.key.get_reference()} of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} while it is still being
generated. Instead of waiting for the whole {TEXT_GENERATION.key.get_reference(phrase="text generation")} to finish, the
{APPLICATION.key.get_reference(phrase="application")} receives the text piece by piece, usually a few
{TOKEN.key.get_reference(phrase="tokens")} at a time, and
can display each piece as soon as it arrives. Streaming does not change the
{COMPLETION.key.get_reference(phrase="completion")}; it only changes when its
parts become available.

---

Without streaming, an {APPLICATION.key.get_reference(phrase="application")} shows nothing for two seconds and
then displays a whole paragraph. With streaming,
the first words appear after a fraction of a second, and the rest of the paragraph follows gradually. The final text
is the same in both cases.

:::question
An {APPLICATION.key.get_reference(phrase="application")} displays each word as soon as it is generated rather than waiting for a paragraph. Which option describes what streaming changes?
- A) The content of the {COMPLETION.key.get_reference(phrase="completion")}
- B) The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}'s size
- C) Only when its parts become available; the {APPLICATION.key.get_reference(phrase="application")} receives text piece by piece as it is generated
- D) The {TOKEN.key.get_reference(phrase="tokens")} themselves
Correct: C
:::
"""


STREAMING = _Streaming(
    key=DefinitionKey(
        name="streaming",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("token streaming", "streaming response"),
)

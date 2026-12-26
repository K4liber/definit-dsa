from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.text_generation import (
    TEXT_GENERATION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.completion import COMPLETION
from definit_db.data.field.computer_science.definitions.fundamental.application import APPLICATION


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
"""


STREAMING = _Streaming(
    key=DefinitionKey(
        name="streaming",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("token streaming", "streaming response"),
)

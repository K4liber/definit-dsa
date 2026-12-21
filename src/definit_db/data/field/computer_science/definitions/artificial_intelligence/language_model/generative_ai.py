from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.artificial_intelligence import (
    ARTIFICIAL_INTELLIGENCE,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training_data import (
    TRAINING_DATA,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.text_generation import (
    TEXT_GENERATION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.fundamental.code import CODE


class _GenerativeAi(Definition):
    plain_mentions = ("based",)

    def _get_content(self) -> str:
        return f"""
Generative AI is the part of
{ARTIFICIAL_INTELLIGENCE.key.get_reference(phrase="artificial intelligence")} that produces new content in
response to a request: text, images, audio, or {CODE.key.get_reference()}. A generative
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} does not look the
answer up in a database. It creates the content step by step, based on patterns that it learned from its
{TRAINING_DATA.key.get_reference(phrase="training data")}. For text, this is the
{TEXT_GENERATION.key.get_reference(phrase="text generation")} of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}. For images, the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} creates a new picture that
matches the request.

---

Asked to `Write a short poem about the sea`, a generative {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
produces new lines that no one has written
before. Asked for `a red bicycle on a beach`, a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} for
images produces a new picture that shows exactly
this, although no such picture is in its {TRAINING_DATA.key.get_reference(phrase="training data")}.
"""


GENERATIVE_AI = _GenerativeAi(
    key=DefinitionKey(
        name="generative AI",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("gen AI", "generative artificial intelligence"),
)

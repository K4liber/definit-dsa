from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.modality import MODALITY
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.embedding import (
    EMBEDDING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT


class _MultimodalModel(Definition):
    plain_mentions = (
        "called",
        "processes",
    )

    def _get_content(self) -> str:
        return f"""
A multimodal model is a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="machine learning model")} that processes more than one kind of
{INPUT_DATA.key.get_reference(phrase="input")} or {OUTPUT.key.get_reference(phrase="output")}, which are called
{MODALITY.key.get_reference(phrase="modalities")}, such as text, images, audio, or
video. The content of each {MODALITY.key.get_reference(phrase="modality")} is turned into
{EMBEDDING.key.get_reference(phrase="embeddings")}, so that the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} can relate the content of one
{MODALITY.key.get_reference(phrase="modality")} to the content of
another. A multimodal {LANGUAGE_MODEL.key.get_reference(phrase="language model")} can, for example, describe an image in
words or answer a question about a picture.

---

A multimodal model receives a photo of a dog together with the question `What is in the picture?`. It processes the
image and the text together and answers `A dog.` A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} that works
with text only cannot use
the photo.
"""


MULTIMODAL_MODEL = _MultimodalModel(
    key=DefinitionKey(
        name="multimodal model",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("multimodal LLM", "multimodal language model"),
)

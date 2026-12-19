from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.text_generation import (
    TEXT_GENERATION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.string import STRING


class _StopSequence(Definition):
    def _get_content(self) -> str:
        return f"""
A stop sequence is a {TOKEN.key.get_reference()} or a {STRING.key.get_reference()} that ends
{TEXT_GENERATION.key.get_reference(phrase="text generation")} as soon as the model produces it.
{TEXT_GENERATION.key.get_reference(phrase="Generation")} stops at that point, and the stop sequence itself is not part
of the output. Stop sequences are used to keep a completion inside the expected format or length, for example to end an
answer at a given line, or before the model starts writing
a new question.

---

A model is asked to list three fruits, one per line, but it tends to continue with more lines after the third one.
Setting the stop sequence to `4.` makes the {TEXT_GENERATION.key.get_reference(phrase="generation")} stop before the
fourth item is written, so the completion contains only the three requested lines.
"""


STOP_SEQUENCE = _StopSequence(
    key=DefinitionKey(
        name="stop sequence",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("stop token", "stop string"),
)

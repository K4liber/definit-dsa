from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.string import STRING
from definit_db.data.field.computer_science.text_generation import TEXT_GENERATION
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.output import OUTPUT


class _StopSequence(Definition):
    forms = ("stop sequences",)

    plain_mentions = (
        "list",
        "point",
        "Setting",
    )

    def _get_content(self) -> str:
        return f"""
A stop sequence is a {TOKEN.key.get_reference()} or a {STRING.key.get_reference()} that ends
{TEXT_GENERATION.key.get_reference(phrase="text generation")} as soon as the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} produces it.
{TEXT_GENERATION.key.get_reference(phrase="Generation")} stops at that point, and the stop sequence itself is not part
of the {OUTPUT.key.get_reference(phrase="output")}. Stop sequences are used to keep a
{COMPLETION.key.get_reference(phrase="completion")} inside the expected format or length, for example to end an
answer at a given line, or before the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} starts writing
a new question.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is asked to list three fruits, one per line, but it
tends to continue with more lines after the third one.
Setting the stop sequence to `4.` makes the {TEXT_GENERATION.key.get_reference(phrase="generation")} stop before the
fourth {ITEM.key.get_reference(phrase="item")} is written, so the
{COMPLETION.key.get_reference(phrase="completion")} contains only the three requested lines.

:::question
What happens when a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} produces a stop sequence during {TEXT_GENERATION.key.get_reference(phrase="text generation")}?
- A) {TEXT_GENERATION.key.get_reference(phrase="Generation")} continues
- B) The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} restarts
- C) {TEXT_GENERATION.key.get_reference(phrase="Generation")} stops at that point and the stop sequence itself is not part of the {OUTPUT.key.get_reference(phrase="output")}
- D) The stop sequence is repeated
Correct: C
:::
"""


STOP_SEQUENCE = _StopSequence(
    key=DefinitionKey(
        name="stop sequence",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("stop token", "stop string"),
)

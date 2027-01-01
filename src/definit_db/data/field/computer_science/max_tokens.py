from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.text_generation import TEXT_GENERATION
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.output import OUTPUT


class _MaxTokens(Definition):
    plain_mentions = (
        "limit",
        "limits",
        "planned",
        "set",
        "setting",
    )

    def _get_content(self) -> str:
        return f"""
Max tokens is a setting that limits the number of
{TOKEN.key.get_reference(phrase="tokens")} that a {COMPLETION.key.get_reference()} may contain. The
{TEXT_GENERATION.key.get_reference(phrase="text generation")} stops when the limit is reached, even if the text is not
finished. A {COMPLETION.key.get_reference(phrase="completion")} that reaches the limit can be cut off before a natural
ending, even in the middle of a sentence. The limit keeps the {OUTPUT.key.get_reference(phrase="output")} shorter, and it keeps a request from using
more
{TOKEN.key.get_reference(phrase="tokens")} than planned.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is asked to `Write a story about a dragon`, and max
tokens is set to 20. The
{TEXT_GENERATION.key.get_reference(phrase="generation")} stops after 20 {TOKEN.key.get_reference(phrase="tokens")}, and
the {COMPLETION.key.get_reference(phrase="completion")} ends with an unfinished sentence, such
as `The dragon opened its`. With a higher limit, the story can be completed.

:::question
If the {TOKEN.key.get_reference(phrase="token")} limit is 10 and a {COMPLETION.key.get_reference(phrase="completion")} has 10 {TOKEN.key.get_reference(phrase="tokens")}, can {TEXT_GENERATION.key.get_reference(phrase="text generation")} continue?
- A) Yes
- B) No, it must stop at the limit
- C) The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} restarts
- D) The limit becomes twice as large
Correct: B
:::
"""


MAX_TOKENS = _MaxTokens(
    key=DefinitionKey(
        name="max tokens",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("maximum tokens", "max completion tokens"),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.string import STRING
from definit_db.data.field.computer_science.definitions.data_structure.primitive.character import CHARACTER
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _Token(Definition):
    forms = ("tokens",)

    plain_mentions = ("space", "unit")

    def _get_content(self) -> str:
        return f"""
A token is the basic unit of text that a {LANGUAGE_MODEL.key.get_reference(phrase="language model")} works with. It is
a short piece of a
{STRING.key.get_reference()}, such as a whole word, a part of a word, a punctuation mark, or a space followed by
a word. A token can be a single {CHARACTER.key.get_reference(phrase="character")} or several of them, and a text
is given to the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} as a {SEQUENCE.key.get_reference()} of
tokens.

---

The text `I like apples` can be split into the tokens `I`, ` like` and ` apples`: each token is a word, and the
space belongs to the token that follows it. A rare word is usually split into smaller pieces, for example
`unbelievable` may become the tokens `un`, `believ` and `able`.
"""


TOKEN = _Token(
    key=DefinitionKey(
        name="token",
        field=FieldName.COMPUTER_SCIENCE,
    ),
)

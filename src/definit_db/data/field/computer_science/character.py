from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.symbol import SYMBOL


class _Character(Definition):
    forms = ("characters",)

    plain_mentions = ("unit",)

    def _get_content(self) -> str:
        return f"""
A single textual {SYMBOL.key.get_reference(phrase="symbol")}, such as a letter,
{DIGIT.key.get_reference(phrase="digit")}, or punctuation mark. It is the atomic unit from which text is
composed: every piece of text consists of characters.

---

The {SYMBOL.key.get_reference(phrase="symbols")} `A`, `7`, and `?` are each a single character. A piece of text such
as `Hello` is built from five 
characters taken together, and each one can be inspected, compared, or replaced independently of the others.

:::question
In this example, how many characters is `Hello` built from?
- A) One
- B) Five
- C) Ten
- D) Two
Correct: B
:::
"""


CHARACTER = _Character(
    key=DefinitionKey(
        name="character",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("char",),
)

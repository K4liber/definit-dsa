from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.string import STRING
from definit_db.data.field.computer_science.substring import SUBSTRING
from definit_db.data.field.computer_science.syntax import SYNTAX
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.set import SET


class _RegularExpression(Definition):
    forms = ("regular expressions",)

    plain_mentions = ("reference",)

    def _get_content(self) -> str:
        return f"""
A {SEQUENCE.key.get_reference(phrase="sequence")} of {CHARACTER.key.get_reference(phrase="characters")} that defines a
search pattern for {STRING.key.get_reference(phrase="strings")}. Regular expressions use special
{SYNTAX.key.get_reference(phrase="syntax")} — including
literal {CHARACTER.key.get_reference(phrase="characters")}, {CHARACTER.key.get_reference(phrase="character")} classes
({SET.key.get_reference(phrase="sets")} like `[0-9]`), quantifiers (such as `+` or `*`), and anchors (such as `^`
and `$`) — to specify patterns for
matching, searching, and manipulating text. Groups and {LABEL.key.get_reference(phrase="labels")} can capture and
reference parts of the matched text.

---

The pattern `[0-9]+` matches one or more {DIGIT.key.get_reference(phrase="digits")}, so it finds
{SUBSTRING.key.get_reference(phrase="substrings")} such
as `42` or `7` inside a longer {STRING.key.get_reference(phrase="string")}. The pattern `^[a-z]+$` matches only
{STRING.key.get_reference(phrase="strings")} that consist entirely of lowercase letters from start to end, such
as `hello` but not `Hello123`.

:::question
What does the regular expression `[0-9]+` match?
- A) Exactly one {DIGIT.key.get_reference(phrase="digit")}
- B) One or more {DIGIT.key.get_reference(phrase="digits")}
- C) Zero or more {DIGIT.key.get_reference(phrase="digits")}
- D) Any letter
Correct: B
:::
"""


REGULAR_EXPRESSION = _RegularExpression(
    DefinitionKey(name="regular expression", field=FieldName.COMPUTER_SCIENCE),
    aliases=["regex"],
)

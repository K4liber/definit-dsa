from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.parsing import PARSING
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.programming_language import PROGRAMMING_LANGUAGE
from definit_db.data.field.computer_science.syntax import SYNTAX
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.symbol import SYMBOL


class _Code(Definition):
    forms = (
        "coded",
        "coding",
    )
    plain_mentions = ("vocabulary",)

    def _get_content(self) -> str:
        return f"""
The textual form of a {PROGRAM.key.get_reference()} written in a
{PROGRAMMING_LANGUAGE.key.get_reference(phrase="programming language")}. 
It is a {SEQUENCE.key.get_reference("sequence")} of
{INSTRUCTION.key.get_reference("instructions")} expressed using the {SYNTAX.key.get_reference(phrase="syntax")}
and vocabulary of a specific language
so that a {COMPUTER.key.get_reference()} can {PARSING.key.get_reference(phrase="parse")} and execute it.

---

The same {INSTRUCTION.key.get_reference(phrase="instruction")} "add two
numbers" can be written as code in many
different {PROGRAMMING_LANGUAGE.key.get_reference(phrase="programming languages")}. In one language it might appear
as `a + b`, in another as a keyword like `ADD`, and in yet another as a single
{SYMBOL.key.get_reference(phrase="symbol")}. Each snippet is valid code in its
own language, but the underlying {INSTRUCTION.key.get_reference(phrase="instruction")} is the same — only the textual
representation differs.

:::question
What is code?
- A) A physical component
- B) A {DATA.key.get_reference(phrase="data")} value
- C) The textual form of a {PROGRAM.key.get_reference(phrase="program")} written in a {PROGRAMMING_LANGUAGE.key.get_reference(phrase="programming language")}: a {SEQUENCE.key.get_reference(phrase="sequence")} of {INSTRUCTION.key.get_reference(phrase="instructions")} a {COMPUTER.key.get_reference(phrase="computer")} can {PARSING.key.get_reference(phrase="parse")} and execute
- D) A user interface
Correct: C
:::
"""


CODE = _Code(
    key=DefinitionKey(
        name="code",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("source code",),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.computer import COMPUTER
from definit_db.data.field.computer_science.definitions.fundamental.parsing import PARSING
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.computer_science.definitions.fundamental.programming_language import PROGRAMMING_LANGUAGE
from definit_db.data.field.computer_science.definitions.fundamental.syntax import SYNTAX
from definit_db.data.field.mathematics.definitions.fundamental.instruction import INSTRUCTION
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE
from definit_db.data.field.mathematics.definitions.fundamental.symbol import SYMBOL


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
"""


CODE = _Code(
    key=DefinitionKey(
        name="code",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("source code",),
)

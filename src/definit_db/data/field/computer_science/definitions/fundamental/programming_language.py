from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.computer import COMPUTER
from definit_db.data.field.computer_science.definitions.fundamental.parsing import PARSING
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.computer_science.definitions.fundamental.syntax import SYNTAX
from definit_db.data.field.mathematics.definitions.fundamental.instruction import INSTRUCTION
from definit_db.data.field.mathematics.definitions.fundamental.operation import OPERATION
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE
from definit_db.data.field.mathematics.definitions.fundamental.symbol import SYMBOL


class _ProgrammingLanguage(Definition):
    forms = ("programming languages",)

    plain_mentions = (
        "means",
        "vocabulary",
    )

    def _get_content(self) -> str:
        return f"""
A formal system of {SYNTAX.key.get_reference(phrase="syntax")} and vocabulary used to write
{PROGRAM.key.get_reference("programs")} as text. It defines which 
{SEQUENCE.key.get_reference("sequences")} of {INSTRUCTION.key.get_reference("instructions")} are valid 
and what each one means, so that a {COMPUTER.key.get_reference()} can {PARSING.key.get_reference(phrase="parse")}
and execute them.

---

Different programming languages use different {SYMBOL.key.get_reference(phrase="symbols")} and keywords for the same
{OPERATION.key.get_reference()}. The
{INSTRUCTION.key.get_reference(phrase="instruction")} "add two numbers" might
be written with a `+` {SYMBOL.key.get_reference(phrase="symbol")} in one
language, a keyword like `ADD` in another, or a single {SYMBOL.key.get_reference(phrase="symbol")} in a third. Each
language provides its own {SYNTAX.key.get_reference(phrase="syntax")} for
expressing the same underlying {INSTRUCTION.key.get_reference(phrase="instruction")}.
"""


PROGRAMMING_LANGUAGE = _ProgrammingLanguage(
    key=DefinitionKey(
        name="programming language",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["coding language"],
)

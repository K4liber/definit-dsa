from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.application import APPLICATION
from definit_db.data.field.computer_science.definitions.fundamental.operation import OPERATION
from definit_db.data.field.computer_science.definitions.fundamental.processor import PROCESSOR
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.resources import RESOURCES
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.instruction import INSTRUCTION


class _Concurrency(Definition):
    plain_mentions = (
        "processing",
        "streams",
    )

    def _get_content(self) -> str:
        return f"""
The ability of a {PROGRAM.key.get_reference()} to execute multiple tasks or {OPERATION.key.get_reference("operations")}
simultaneously or in overlapping time periods. In concurrent execution, multiple streams of
{INSTRUCTION.key.get_reference("instructions")} make progress without necessarily running at the exact same instant,
allowing for more {EFFICIENCY.key.get_reference(phrase="efficient")} use of system
{RESOURCES.key.get_reference(phrase="resources")} and improved
responsiveness. Concurrency enables {PROGRAM.key.get_reference(phrase="programs")} to handle multiple
{OPERATION.key.get_reference(phrase="operations")} such as user {INPUT_DATA.key.get_reference(phrase="input")} or
background processing at the same time.

---

A web browser that downloads images while the user scrolls a page is not running both tasks at the exact same instant on
a single {PROCESSOR.key.get_reference()}. Instead, the {PROCESSOR.key.get_reference(phrase="processor")} rapidly
switches between the two {INSTRUCTION.key.get_reference(phrase="instruction")} streams, so each makes progress and the
{APPLICATION.key.get_reference(phrase="application")} stays responsive.
"""


CONCURRENCY = _Concurrency(
    DefinitionKey(name="concurrency", field=FieldName.COMPUTER_SCIENCE),
    aliases=("concurrent computing",),
)

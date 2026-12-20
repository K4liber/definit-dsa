from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.agents.agent import AGENT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.agents.tool import TOOL
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.completion import COMPLETION
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.mathematics.definitions.fundamental.call import CALL
from definit_db.data.field.mathematics.definitions.fundamental.iteration import ITERATION
from definit_db.data.field.mathematics.definitions.fundamental.loop import LOOP
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT


class _AgentLoop(Definition):
    plain_mentions = (
        "calls",
        "cycle",
        "limit",
    )

    def _get_content(self) -> str:
        return f"""
The agent loop is the cycle that an {AGENT.key.get_reference()} runs through again and again. The
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} receives the current {CONTEXT.key.get_reference()} and the
descriptions of the available {TOOL.key.get_reference(phrase="tools")}. It chooses an action: it calls a
{TOOL.key.get_reference(phrase="tool")}, or it writes the final {COMPLETION.key.get_reference()}. The
{PROGRAM.key.get_reference()} executes the action and adds the {RESULT.key.get_reference(phrase="result")} to the
{CONTEXT.key.get_reference(phrase="context")}. Then the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}
is {CALL.key.get_reference(phrase="called")} again with the longer
{CONTEXT.key.get_reference(phrase="context")}. Each {ITERATION.key.get_reference()} of the {LOOP.key.get_reference()} is
one step of the {AGENT.key.get_reference(phrase="agent")}. The {LOOP.key.get_reference(phrase="loop")} ends when the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} gives a final answer, or when a limit, such as a maximum
{NUMBER.key.get_reference(phrase="number")} of steps, is reached.

---

An {AGENT.key.get_reference(phrase="agent")} that answers a question about documents goes through four steps.

1. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} calls the {TOOL.key.get_reference(phrase="tool")}
`search_documents`. The
{PROGRAM.key.get_reference(phrase="program")} runs the search and adds the 5
{RESULT.key.get_reference(phrase="results")} to the
{CONTEXT.key.get_reference(phrase="context")}.

2. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} calls the {TOOL.key.get_reference(phrase="tool")}
`read_document` for the first {RESULT.key.get_reference(phrase="result")}. The
{PROGRAM.key.get_reference(phrase="program")} adds the content of the
document to the {CONTEXT.key.get_reference(phrase="context")}.

3. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} sees that the document is outdated and repeats the
search with other words. The
{PROGRAM.key.get_reference(phrase="program")}
adds the new {RESULT.key.get_reference(phrase="results")} to the {CONTEXT.key.get_reference(phrase="context")}.

4. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} writes the final answer. The
{LOOP.key.get_reference(phrase="loop")} ends.
"""


AGENT_LOOP = _AgentLoop(
    key=DefinitionKey(
        name="agent loop",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("agentic loop",),
)

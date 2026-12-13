from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.agents.agent import AGENT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.agents.tool import TOOL
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.completion import COMPLETION
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.mathematics.definitions.fundamental.iteration import ITERATION
from definit_db.data.field.mathematics.definitions.fundamental.loop import LOOP


class _AgentLoop(Definition):
    def _get_content(self) -> str:
        return f"""
The agent loop is the cycle that an {AGENT.key.get_reference()} runs through again and again. The
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} receives the current {CONTEXT.key.get_reference()} and
the descriptions of the available {TOOL.key.get_reference(phrase="tools")}. It chooses an action: it calls a
tool, or it writes the final {COMPLETION.key.get_reference()}. The {PROGRAM.key.get_reference()} executes the
action and adds the result to the context. Then the model is called again with the longer context. Each
{ITERATION.key.get_reference()} of the {LOOP.key.get_reference()} is one step of the agent. The loop ends when the
model gives a final answer, or when a limit, such as a maximum number of steps, is reached.

---

An agent that answers a question about documents goes through four steps.

1. The model calls the tool `search_documents`. The program runs the search and adds the 5 results to the
context.

2. The model calls the tool `read_document` for the first result. The program adds the content of the
document to the context.

3. The model sees that the document is outdated and repeats the search with other words. The program
adds the new results to the context.

4. The model writes the final answer. The loop ends.
"""


AGENT_LOOP = _AgentLoop(
    key=DefinitionKey(
        name="agent loop",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("agentic loop",),
)

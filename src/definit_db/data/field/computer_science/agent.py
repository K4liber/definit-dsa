from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.software_system import SOFTWARE_SYSTEM
from definit_db.data.field.computer_science.tool import TOOL
from definit_db.data.field.computer_science.tool_calling import TOOL_CALLING
from definit_db.data.field.mathematics.loop import LOOP
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Agent(Definition):
    forms = (
        "agents",
        "agentic",
    )

    plain_mentions = ("calls",)

    def _get_content(self) -> str:
        return f"""
An agent is a {SOFTWARE_SYSTEM.key.get_reference(phrase="software system")} in which a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} decides, step by step, what to do next to reach a
goal. The agent acts through {TOOL_CALLING.key.get_reference(phrase="tool calling")}: it chooses a
{TOOL.key.get_reference()}, the {PROGRAM.key.get_reference()} runs it, and the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} looks at the {RESULT.key.get_reference(phrase="result")}
before
it chooses the next action. In contrast to a single {COMPLETION.key.get_reference()}, an agent works in a
{LOOP.key.get_reference()}, and the {SEQUENCE.key.get_reference()} of its actions is not fixed by the programmer.
The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} decides it while the agent works.

---

A user asks an agent `Find the cheapest flight to Paris next Monday and book it.`. The agent calls a search
{TOOL.key.get_reference(phrase="tool")} and reads the {RESULT.key.get_reference(phrase="results")}. When no flight
is found, it changes the search. It
compares the offers, and in the end it calls the booking {TOOL.key.get_reference(phrase="tool")}. Which steps the agent
takes, and how many, is decided by the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} while it works.

:::question
How does an agent differ from a single {COMPLETION.key.get_reference(phrase="completion")}?
- A) It works in a {LOOP.key.get_reference(phrase="loop")}: the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} decides step by step what to do next through {TOOL_CALLING.key.get_reference(phrase="tool calling")}, and the {SEQUENCE.key.get_reference(phrase="sequence")} of actions is not fixed by the programmer
- B) It uses no {TOOL.key.get_reference(phrase="tools")}
- C) It has no goal
- D) It is faster
Correct: A
:::
"""


AGENT = _Agent(
    key=DefinitionKey(
        name="agent",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("AI agent", "LLM agent", "agentic system"),
)

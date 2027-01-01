from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.agent import AGENT
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.tool import TOOL
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.solution import SOLUTION


class _Planning(Definition):
    forms = (
        "plan",
        "planned",
    )
    plain_mentions = ("calls",)

    def _get_content(self) -> str:
        return f"""
Planning is the step in which an {AGENT.key.get_reference()} decides which actions it will take and in which
{ORDER.key.get_reference(phrase="order")},
before it carries them out. A plan can be made once at the beginning, for example as a {LIST.key.get_reference()} of
steps that the {AGENT.key.get_reference(phrase="agent")} writes for itself, or it can be changed after every action,
when the {AGENT.key.get_reference(phrase="agent")} sees the {RESULT.key.get_reference(phrase="result")} of the
previous step. Planning is what lets an
{AGENT.key.get_reference(phrase="agent")} {SOLUTION.key.get_reference(phrase="solve")} a task that needs many steps and several
{TOOL.key.get_reference(phrase="tools")}.

---

For the task `Compare the sales of the last three months and write a report`, the
{AGENT.key.get_reference(phrase="agent")} first writes the
plan: `1. Get the sales data for each month. 2. Calculate the changes between the months. 3. Write the report.` It
carries out the steps one by one. When the {DATA.key.get_reference(phrase="data")} for March turns out to be
missing, the
{AGENT.key.get_reference(phrase="agent")} changes the plan and first calls a {TOOL.key.get_reference(phrase="tool")}
that finds the missing {DATA.key.get_reference(phrase="data")}.

:::question
When can an {AGENT.key.get_reference(phrase="agent")}'s plan be changed?
- A) Never
- B) Only by the user
- C) After every action, when the {AGENT.key.get_reference(phrase="agent")} sees the {RESULT.key.get_reference(phrase="result")} of the previous step
- D) Only before the {AGENT.key.get_reference(phrase="agent")} sees a {RESULT.key.get_reference(phrase="result")}
Correct: C
:::
"""


PLANNING = _Planning(
    key=DefinitionKey(
        name="planning",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("agent planning",),
)

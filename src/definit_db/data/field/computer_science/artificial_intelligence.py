from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.machine import MACHINE
from definit_db.data.field.computer_science.program import PROGRAM


class _ArtificialIntelligence(Definition):
    plain_mentions = (
        "based",
        "computer",
        "messages",
    )

    def _get_content(self) -> str:
        return f"""
Artificial intelligence is the ability of a {MACHINE.key.get_reference()} to perform tasks that are typically
associated with intelligent beings, such as understanding language, recognizing images, reasoning, or making
decisions. It is also the name of the field of computer science that creates such
{PROGRAM.key.get_reference(phrase="programs")}. An AI system is not given an explicit rule for every possible
situation; instead, it is designed to act based on the {DATA.key.get_reference()} it receives.

---

A spam filter is an example of AI: it examines each incoming email and decides whether the email is unwanted.
Instead of relying only on a fixed {LIST.key.get_reference(phrase="list")} of banned words written by a person, the
filter can notice patterns in
the emails that users have marked as spam, and use these patterns to judge new messages it has never seen before.

:::question
In this example, what makes the spam filter an example of AI rather than a fixed rule {LIST.key.get_reference(phrase="list")}?
- A) It acts based on the {DATA.key.get_reference(phrase="data")} it receives instead of an explicit rule for every situation
- B) It is written in Python
- C) It runs on a laptop
- D) It uses the internet
Correct: A
:::
"""


ARTIFICIAL_INTELLIGENCE = _ArtificialIntelligence(
    key=DefinitionKey(
        name="artificial intelligence",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("AI",),
)

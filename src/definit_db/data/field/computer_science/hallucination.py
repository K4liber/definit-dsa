from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.probability import PROBABILITY


class _Hallucination(Definition):
    forms = ("hallucinations",)

    plain_mentions = (
        "states",
        "based",
        "references",
    )

    def _get_content(self) -> str:
        return f"""
A hallucination is a {COMPLETION.key.get_reference()} in which a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} states something untrue or
made up, presented as confidently as a correct statement. It occurs because a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} chooses its
{TOKEN.key.get_reference(phrase="tokens")} based on {PROBABILITY.key.get_reference(phrase="probability")}, not on a
check of facts: it does not
look up facts and cannot tell whether a statement is true. Typical hallucinations are invented facts,
dates, names, or references to things that do not exist.

---

Asked `Who wrote the novel The Silent Marsh?`, a {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} may
answer `The Silent Marsh was written by the
novelist Anna Kovic in 1987`. Neither the book nor the author exists: the answer is only a plausible
continuation of the question, written in the same confident tone as a correct answer.

:::question
A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} confidently names a book and author that do not exist. Which option explains why this can happen?
- A) They check facts carefully
- B) They are always wrong
- C) They run out of memory
- D) They choose {TOKEN.key.get_reference(phrase="tokens")} based on {PROBABILITY.key.get_reference(phrase="probability")}, not on a check of facts
Correct: D
:::
"""


HALLUCINATION = _Hallucination(
    key=DefinitionKey(
        name="hallucination",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("AI hallucination", "model hallucination"),
)

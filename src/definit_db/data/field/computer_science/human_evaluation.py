from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.agent import AGENT
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.evaluation import EVALUATION
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.mathematics.criterion import CRITERION
from definit_db.data.field.mathematics.set import SET


class _HumanEvaluation(Definition):
    plain_mentions = ("measure",)

    def _get_content(self) -> str:
        return f"""
Human evaluation is an {EVALUATION.key.get_reference(phrase="evaluation")} in which people judge the
{COMPLETION.key.get_reference(phrase="completions")} of a {LANGUAGE_MODEL.key.get_reference(phrase="language model")}.
The judges follow a fixed {SET.key.get_reference()} of {CRITERION.key.get_reference(phrase="criteria")}, such as
correctness, completeness, or style, and they give a score or compare two
{COMPLETION.key.get_reference(phrase="completions")}. Human evaluation can judge qualities that are hard to measure
automatically, such as whether a text is helpful or appropriate. It is slow and expensive, and the judgments of
different people do not always agree.

---

Two versions of a support {AGENT.key.get_reference(phrase="agent")} answer the same 100 customer questions. Three
support employees
read each pair of answers without knowing which version wrote which answer, and they pick the better
one. Version A wins 68 of the pairs. The team decides to release version A, although an automatic
{EVALUATION.key.get_reference(phrase="evaluation")} did not show a difference between the two versions.

:::question
Three people give different judgments and need a week to rate 100 pairs. Which option identifies the disadvantage?
- A) It is fast and cheap
- B) It cannot judge style
- C) It uses no {CRITERION.key.get_reference(phrase="criteria")}
- D) It is slow and expensive, and judgments of different people do not always agree
Correct: D
:::
"""


HUMAN_EVALUATION = _HumanEvaluation(
    key=DefinitionKey(
        name="human evaluation",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("human eval", "human-in-the-loop evaluation"),
)

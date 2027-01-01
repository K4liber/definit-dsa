from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.context_retrieval import CONTEXT_RETRIEVAL
from definit_db.data.field.computer_science.hallucination import HALLUCINATION
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.metric import METRIC


class _Grounding(Definition):
    forms = ("grounded",)

    plain_mentions = ("degree",)

    def _get_content(self) -> str:
        return f"""
Grounding is the degree to which a {COMPLETION.key.get_reference()} of a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} is supported by the {INFORMATION.key.get_reference()} that
was given to the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} in its {CONTEXT.key.get_reference()}. A
{COMPLETION.key.get_reference(phrase="completion")} is
grounded when every statement in it can be found in the given {INFORMATION.key.get_reference(phrase="information")}, for
example in documents that were found for the request with {CONTEXT_RETRIEVAL.key.get_reference(phrase="context retrieval")}. Grounding is a
{METRIC.key.get_reference(phrase="measure")} for {HALLUCINATION.key.get_reference(phrase="hallucinations")}: it is
checked by comparing the {COMPLETION.key.get_reference(phrase="completion")} with the given
{INFORMATION.key.get_reference(phrase="information")}, by a person or by a
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} answers `Employees get 25 vacation days per year`. The
document that was given to it says
`Employees receive 25 days of paid vacation each year`. The answer is grounded, because it is fully
supported by the document. If the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} had answered `30 days`,
the answer would not be grounded,
although it is written in the same confident tone.

:::question
In this example, why is the answer grounded?
- A) When every statement in it can be found in the {INFORMATION.key.get_reference(phrase="information")} given to the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} in its {CONTEXT.key.get_reference(phrase="context")}
- B) When it is long
- C) When it is creative
- D) When it uses many {TOKEN.key.get_reference(phrase="tokens")}
Correct: A
:::
"""


GROUNDING = _Grounding(
    key=DefinitionKey(
        name="grounding",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("groundedness",),
)

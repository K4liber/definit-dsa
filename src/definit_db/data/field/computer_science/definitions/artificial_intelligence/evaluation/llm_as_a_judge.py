from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.evaluation.evaluation import EVALUATION
from definit_db.data.field.computer_science.definitions.artificial_intelligence.evaluation.human_evaluation import (
    HUMAN_EVALUATION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.structured_output import (
    STRUCTURED_OUTPUT,
)
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.instruction import INSTRUCTION
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.problem.criterion import CRITERION


class _LlmAsAJudge(Definition):
    def _get_content(self) -> str:
        return f"""
LLM-as-a-judge is a method of {EVALUATION.key.get_reference(phrase="evaluation")} in which a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} is used to judge the
{OUTPUT.key.get_reference(phrase="output")} of another
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} or system. The judge
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} receives the
{INPUT_DATA.key.get_reference(phrase="input")}, the
{OUTPUT.key.get_reference(phrase="output")}, and the {CRITERION.key.get_reference(phrase="criteria")}, and it
returns a score or a
comparison, usually as a {STRUCTURED_OUTPUT.key.get_reference(phrase="structured output")}.
LLM-as-a-judge is faster and cheaper than {HUMAN_EVALUATION.key.get_reference(phrase="human evaluation")},
and it can run after every change. Its judgments can be biased, for example toward longer
{OUTPUT.key.get_reference(phrase="outputs")} or
toward its own style. They have to be checked against the judgments of people.

---

To evaluate summaries, a judge {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} receives for each summary
the original document, the summary,
and the {INSTRUCTION.key.get_reference(phrase="instruction")}
`Rate the summary from 1 to 5 for how well it covers the main points of the
document. Reply with the {NUMBER.key.get_reference(phrase="number")}
only.`. The judge returns a {NUMBER.key.get_reference(phrase="number")} for each summary. The average of
the {NUMBER.key.get_reference(phrase="numbers")} is used to compare two
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="models")}.
"""


LLM_AS_A_JUDGE = _LlmAsAJudge(
    key=DefinitionKey(
        name="LLM-as-a-judge",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("LLM as a judge", "model-as-a-judge", "AI judge"),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.context_retrieval import CONTEXT_RETRIEVAL
from definit_db.data.field.computer_science.hallucination import HALLUCINATION
from definit_db.data.field.computer_science.knowledge_base import KNOWLEDGE_BASE
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.computer_science.training_data import TRAINING_DATA
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.instruction import INSTRUCTION


class _RetrievalAugmentedGeneration(Definition):
    plain_mentions = (
        "based",
    )

    def _get_content(self) -> str:
        return f"""
Retrieval-augmented generation is a technique in which the {INFORMATION.key.get_reference()} that is relevant to a
request is first found with {CONTEXT_RETRIEVAL.key.get_reference(phrase="context retrieval")} from a
{KNOWLEDGE_BASE.key.get_reference(phrase="knowledge base")} and then given to a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} in the {PROMPT.key.get_reference()}, together with the
request. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} answers based on the retrieved
{INFORMATION.key.get_reference(phrase="information")} and not only on
what it learned during {TRAINING.key.get_reference()}. RAG makes it possible to use private
{INFORMATION.key.get_reference(phrase="information")} and {INFORMATION.key.get_reference(phrase="information")} that
changes often, without {TRAINING.key.get_reference(phrase="retraining")} the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")}. It can also give fewer
{HALLUCINATION.key.get_reference(phrase="hallucinations")}
about the retrieved {INFORMATION.key.get_reference(phrase="information")}, because the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} does not have to recall it, but answers should still be checked.

---

An employee asks `How many vacation days do I get?`. The system retrieves the paragraph of the employee handbook that
describes the vacation days. It builds the {PROMPT.key.get_reference(phrase="prompt")} from three parts: the
{INSTRUCTION.key.get_reference(phrase="instruction")} `Answer the question using only the text below.`, the
paragraph of the handbook, and the question of the
employee. The {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} answers with the
number from the handbook, even if this
number was not in its {TRAINING_DATA.key.get_reference(phrase="training data")}.

:::question
A system retrieves a handbook paragraph and places it in the {PROMPT.key.get_reference(phrase="prompt")} before the question. Which option describes how this changes the basis for the answer?
- A) It answers only from {TRAINING_DATA.key.get_reference(phrase="training data")}
- B) It removes the {PROMPT.key.get_reference(phrase="prompt")}
- C) It uses no {CONTEXT.key.get_reference(phrase="context")}
- D) Relevant {INFORMATION.key.get_reference(phrase="information")} is first found with {CONTEXT_RETRIEVAL.key.get_reference(phrase="context retrieval")} and given to the {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} in the {PROMPT.key.get_reference(phrase="prompt")}, so it answers based on retrieved {INFORMATION.key.get_reference(phrase="information")} and not only on what it learned during {TRAINING.key.get_reference(phrase="training")}
Correct: D
:::
"""


RETRIEVAL_AUGMENTED_GENERATION = _RetrievalAugmentedGeneration(
    key=DefinitionKey(
        name="retrieval-augmented generation",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("RAG", "retrieval augmented generation"),
)

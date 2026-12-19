from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training_data import (
    TRAINING_DATA,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.hallucination import (
    HALLUCINATION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.retrieval.knowledge_base import (
    KNOWLEDGE_BASE,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.retrieval.retrieval import RETRIEVAL
from definit_db.data.field.mathematics.definitions.fundamental.information import INFORMATION


class _RetrievalAugmentedGeneration(Definition):
    def _get_content(self) -> str:
        return f"""
Retrieval-augmented generation (RAG) is a technique in which the {INFORMATION.key.get_reference()} that is relevant to a
request is first found with {RETRIEVAL.key.get_reference()} from a
{KNOWLEDGE_BASE.key.get_reference(phrase="knowledge base")} and then given to a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")} in the {PROMPT.key.get_reference()}, together with the
request. The model answers based on the retrieved {INFORMATION.key.get_reference(phrase="information")} and not only on
what it learned during {TRAINING.key.get_reference()}. RAG makes it possible to use private
{INFORMATION.key.get_reference(phrase="information")} and {INFORMATION.key.get_reference(phrase="information")} that
changes often, without retraining the model. It also reduces {HALLUCINATION.key.get_reference(phrase="hallucinations")}
about the retrieved {INFORMATION.key.get_reference(phrase="information")}, because the model does not have to recall it.

---

An employee asks `How many vacation days do I get?`. The system retrieves the paragraph of the employee handbook that
describes the vacation days. It builds the {PROMPT.key.get_reference(phrase="prompt")} from three parts: the
instruction `Answer the question using only the text below.`, the paragraph of the handbook, and the question of the
employee. The model answers with the number from the handbook, although this number is not in its
{TRAINING_DATA.key.get_reference(phrase="training data")}.
"""


RETRIEVAL_AUGMENTED_GENERATION = _RetrievalAugmentedGeneration(
    key=DefinitionKey(
        name="retrieval-augmented generation",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("RAG", "retrieval augmented generation"),
)

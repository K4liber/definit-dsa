from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.prompt_engineering import PROMPT_ENGINEERING
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.computer_science.variable import VARIABLE
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.order import ORDER


class _PromptTemplate(Definition):
    def _get_content(self) -> str:
        return f"""
A prompt template is a reusable {PROMPT.key.get_reference()} with placeholders that are filled with concrete values each
time it is used. The template fixes the wording and the {ORDER.key.get_reference(phrase="order")} of the
{INSTRUCTION.key.get_reference(phrase="instructions")}, while the placeholders are the
{VARIABLE.key.get_reference(phrase="variables")} whose values change between requests. A template makes it possible to
use the same {PROMPT_ENGINEERING.key.get_reference(phrase="prompt design")} for many different
{INPUT_DATA.key.get_reference(phrase="inputs")}, without rewriting the
{PROMPT.key.get_reference(phrase="prompt")} each time.

---

The template `Classify this review as positive or negative: {{review}}` contains the placeholder `{{review}}`. For a new
review, the {APPLICATION.key.get_reference(phrase="application")} replaces the placeholder with the text of the
review: `Classify this review as positive or negative: The battery lasts forever.` The
{INSTRUCTION.key.get_reference(phrase="instruction")} is the same for every review; only the inserted text changes.

:::question
A template contains `{{review}}`, and an {APPLICATION.key.get_reference(phrase="application")} fills it with a different review each time. Which option best classifies `{{review}}`?
- A) A placeholder filled with a concrete value each time the template is used
- B) A final value
- C) A fixed {INSTRUCTION.key.get_reference(phrase="instruction")}
- D) A {TOKEN.key.get_reference(phrase="token")} id
Correct: A
:::
"""


PROMPT_TEMPLATE = _PromptTemplate(
    key=DefinitionKey(
        name="prompt template",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("prompt templating",),
)

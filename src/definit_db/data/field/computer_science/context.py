from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.model_parameter import MODEL_PARAMETER
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Context(Definition):
    plain_mentions = ("based",)

    def _get_content(self) -> str:
        return f"""
The context is the {SEQUENCE.key.get_reference()} of {TOKEN.key.get_reference(phrase="tokens")} that a
{LANGUAGE_MODEL.key.get_reference(phrase="language model")}
takes into account when it produces its {OUTPUT.key.get_reference(phrase="output")}. Every
{TOKEN.key.get_reference(phrase="token")} in the context can influence the
{OUTPUT.key.get_reference(phrase="output")}, but the {MODEL_PARAMETER.key.get_reference(phrase="parameters")} and rules
used to choose the next {TOKEN.key.get_reference(phrase="token")} also influence it.
The context starts with the {PROMPT.key.get_reference(phrase="prompt")} and grows with every
{TOKEN.key.get_reference(phrase="token")} the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} generates.

---

A {MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} is given the {PROMPT.key.get_reference(phrase="prompt")}
`Translate to French: hello`, and
the {TOKEN.key.get_reference(phrase="tokens")} of this
{PROMPT.key.get_reference(phrase="prompt")} form the context. After the
{MACHINE_LEARNING_MODEL.key.get_reference(phrase="model")} generates `Bonjour`,
the context consists of the {PROMPT.key.get_reference(phrase="prompt")} followed by `Bonjour`,
and the next {TOKEN.key.get_reference(phrase="token")} is
chosen based on this longer context.

:::question
After `Translate to French: hello` and then `Bonjour`, what can influence what comes next?
- A) Every {TOKEN.key.get_reference(phrase="token")} in the context, the {MODEL_PARAMETER.key.get_reference(phrase="parameters")}, and the rules used to choose the next {TOKEN.key.get_reference(phrase="token")} can influence the {OUTPUT.key.get_reference(phrase="output")}
- B) Only the {PROMPT.key.get_reference(phrase="prompt")}
- C) Only the last {TOKEN.key.get_reference(phrase="token")}
- D) {TOKEN.key.get_reference(phrase="Tokens")} outside the context
Correct: A
:::
"""


CONTEXT = _Context(
    key=DefinitionKey(
        name="context",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("model context",),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.observable import OBSERVABLE
from definit_db.data.field.mathematics.randomness import RANDOMNESS


class _Information(Definition):
    plain_mentions = (
        "power",
        "process",
        "refers",
    )

    def _get_content(self) -> str:
        return f"""
An abstract concept that refers to something which has the power to inform. Any natural process that is not completely 
{RANDOMNESS.key.get_reference(phrase="random")} and any {OBSERVABLE.key.get_reference(phrase="observable")} pattern in 
any medium can be said to convey some amount of information.

---

Whether an {OBJECT.key.get_reference("object")} is present or absent at a given place 
conveys information about that place.

:::question
A light is on at one place and off at another, and this {OBSERVABLE.key.get_reference(phrase="observable")} difference is non-{RANDOMNESS.key.get_reference(phrase="random")}. Which option best classifies what this conveys?
- A) Only when nothing is there
- B) When an {OBJECT.key.get_reference(phrase="object")} is present or absent there, or a non-{RANDOMNESS.key.get_reference(phrase="random")} {OBSERVABLE.key.get_reference(phrase="observable")} pattern appears
- C) Never
- D) Only when the pattern is completely {RANDOMNESS.key.get_reference(phrase="random")}
Correct: B
:::
"""


INFORMATION = _Information(
    key=DefinitionKey(
        name="information",
        field=FieldName.MATHEMATICS,
    )
)

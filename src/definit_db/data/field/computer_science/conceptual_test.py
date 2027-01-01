from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.code import CODE
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.queue import QUEUE
from definit_db.data.field.computer_science.test import TEST
from definit_db.data.field.mathematics.criterion import CRITERION
from definit_db.data.field.mathematics.item import ITEM


class _ConceptualTest(Definition):
    plain_mentions = ("model",)

    def _get_content(self) -> str:
        return f"""
A {TEST.key.get_reference("test")} used to check understanding of an idea,
model, or design, rather than to execute {CODE.key.get_reference()}.

A conceptual test evaluates whether some {CRITERION.key.get_reference("criteria")} are satisfied.

---

Before writing any {CODE.key.get_reference(phrase="code")}, a designer might ask: "If the {QUEUE.key.get_reference()} is
empty and we try to remove an {ITEM.key.get_reference(phrase="element")}, what should happen? Answering "it should
report that there is nothing to remove, not crash" is a conceptual test — it checks that the design handles the empty
case correctly,
without yet building anything.

:::question
Before anything is built, a designer specifies how a failure case should be handled. Which option best classifies this check?
- A) The correctness of running {CODE.key.get_reference(phrase="code")}
- B) The speed of a {PROGRAM.key.get_reference(phrase="program")}
- C) The understanding of an idea, model, or design, rather than the execution of {CODE.key.get_reference(phrase="code")}
- D) The size of the {CODE.key.get_reference(phrase="code")}
Correct: C
:::
"""


CONCEPTUAL_TEST = _ConceptualTest(
    key=DefinitionKey(
        name="conceptual test",
        field=FieldName.COMPUTER_SCIENCE,
    )
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.collection import COLLECTION
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.set import SET


class _Stack(Definition):
    forms = (
        "stacked",
        "stacking",
    )

    def _get_content(self) -> str:
        return f"""
A stack is a {DATA_STRUCTURE.key.get_reference(phrase="data structure")} in which the 
{ITEM.key.get_reference(phrase="element")} added last is the first one to be removed. It serves as a 
{COLLECTION.key.get_reference(phrase="collection")} of {ITEM.key.get_reference(phrase="elements")} with two main 
{OPERATION.key.get_reference(phrase="operations")}:

- Push, which adds an {ITEM.key.get_reference(phrase="element")} to the
{COLLECTION.key.get_reference(phrase="collection")}, and

- Pop, which removes the most recently added {ITEM.key.get_reference(phrase="element")}.

Additionally, a peek {OPERATION.key.get_reference(phrase="operation")} can, without modifying the stack, return the
value of the last {ITEM.key.get_reference(phrase="element")} added. The name stack is an analogy to a
{SET.key.get_reference(phrase="set")} of physical {ITEM.key.get_reference(phrase="items")} stacked one atop another,
such as a stack of plates.

---

Starting empty, pushing A, then B, then C places C on top. The first pop removes C, the most recently added 
{ITEM.key.get_reference(phrase="element")}; the next removes B; the last removes A. 
The {ITEM.key.get_reference(phrase="element")} added last is always the one removed next.

:::question
A stack supports push and pop. Which {ITEM.key.get_reference(phrase="element")} does pop remove first?
- A) The {ITEM.key.get_reference(phrase="element")} added first
- B) The {ITEM.key.get_reference(phrase="element")} added last
- C) The smallest {ITEM.key.get_reference(phrase="element")}
- D) A {RANDOMNESS.key.get_reference(phrase="random")} {ITEM.key.get_reference(phrase="element")}
Correct: B
:::
"""


STACK = _Stack(
    key=DefinitionKey(
        name="stack",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["LIFO stack"],
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.domain import DOMAIN
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.outcome import OUTCOME
from definit_db.data.field.mathematics.probability import PROBABILITY
from definit_db.data.field.mathematics.set import SET


class _Distribution(Definition):
    forms = ("distributed", "distributions")

    def _get_content(self) -> str:
        return f"""
A distribution describes how values (or {OUTCOME.key.get_reference(phrase="outcomes")}) are spread over a {DOMAIN.key.get_reference(phrase="domain")}.
Typically it associates {ITEM.key.get_reference(phrase="elements")} of a {SET.key.get_reference("set")} or values to 
their frequencies or {PROBABILITY.key.get_reference(phrase="probabilities")}, describing how likely or how common 
different {OBJECT.key.get_reference(phrase="objects")} are.

---

A six-sided die has the following distribution over its {OUTCOME.key.get_reference(phrase="outcomes")}:

{OUTCOME.key.get_reference(phrase="Outcome")}:     1     2     3     4     5     6

{PROBABILITY.key.get_reference(phrase="Probability")}: 1/6   1/6   1/6   1/6   1/6   1/6

Each {OUTCOME.key.get_reference()} is equally likely. A loaded die might have a different distribution:

{OUTCOME.key.get_reference(phrase="Outcome")}:     1     2     3     4     5     6

{PROBABILITY.key.get_reference(phrase="Probability")}: 0.1   0.1   0.1   0.1   0.1   0.5

Here the value 6 is five times more likely than any other {OUTCOME.key.get_reference()}. Both are valid distributions
because all {PROBABILITY.key.get_reference(phrase="probabilities")} are in [0, 1] and sum to 1.

:::question
One die assigns {PROBABILITY.key.get_reference(phrase="probabilities")} 0.2 and 0.8 to its two {OUTCOME.key.get_reference(phrase="outcomes")}, while another assigns 1/2 to each. Which option describes what differs?
- A) The {PROBABILITY.key.get_reference(phrase="probabilities")} assigned to the {OUTCOME.key.get_reference(phrase="outcomes")}: how values are spread over the {DOMAIN.key.get_reference(phrase="domain")}
- B) Their {DOMAIN.key.get_reference(phrase="domain")}
- C) The number of sides
- D) Nothing
Correct: A
:::
"""


DISTRIBUTION = _Distribution(
    key=DefinitionKey(
        name="distribution",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("probability distribution",),
)

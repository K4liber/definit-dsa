from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.computation.computation import COMPUTATION
from definit_db.data.field.mathematics.definitions.fundamental.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.definitions.fundamental.outcome import OUTCOME
from definit_db.data.field.mathematics.definitions.fundamental.probability import PROBABILITY
from definit_db.data.field.mathematics.definitions.fundamental.randomness import RANDOMNESS
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT
from definit_db.data.field.mathematics.definitions.fundamental.weight import WEIGHT


class _ExpectedValue(Definition):
    forms = (
        "means",
        "meaning",
        "meant",
    )

    def _get_content(self) -> str:
        return f"""
The long-run average value of a {RANDOMNESS.key.get_reference(phrase="random")} {OUTCOME.key.get_reference()}.

For a {DISTRIBUTION.key.get_reference("distribution")}, the expected value is {COMPUTATION.key.get_reference(phrase="computed")} by {WEIGHT.key.get_reference(phrase="weighting")} each
possible value by its {PROBABILITY.key.get_reference()} and summing the {RESULT.key.get_reference(phrase="results")}.

---

Rolling a fair six-sided die gives each {OUTCOME.key.get_reference()} "1" through "6" an equal {PROBABILITY.key.get_reference()} of
"1/6". The expected value of a roll is "(1+2+3+4+5+6) × (1/6) = 3.5", the long-run 
average {RESULT.key.get_reference(phrase="result")} over many rolls.
"""


EXPECTED_VALUE = _ExpectedValue(
    key=DefinitionKey(
        name="expected value",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("expectation", "mean", "EV"),
)

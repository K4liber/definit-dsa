from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.mathematics.variation import VARIATION


class _NoiseInData(Definition):
    forms = ("noise",)

    plain_mentions = ("temperature",)

    def _get_content(self) -> str:
        return f"""
Noise is {VARIATION.key.get_reference(phrase="variation")} in {DATA.key.get_reference(phrase="data")}
that does not come from the pattern we want to learn.

---

A device reports slightly different values each time even when the actual temperature stays the same. These
small differences are noise.

:::question
The same temperature produces slightly different values on repeated checks. Which option best classifies the differences?
- A) Patterns
- B) The {DATA.key.get_reference(phrase="data")} itself
- C) Noise: {VARIATION.key.get_reference(phrase="variation")} in {DATA.key.get_reference(phrase="data")} that does not come from the pattern we want to learn
- D) Averages
Correct: C
:::
"""


NOISE_IN_DATA = _NoiseInData(
    key=DefinitionKey(name="noise in data", field=FieldName.COMPUTER_SCIENCE),
)

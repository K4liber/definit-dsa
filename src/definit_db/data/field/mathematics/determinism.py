from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.call import CALL
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.variation import VARIATION


class _Determinism(Definition):
    forms = (
        "deterministic",
        "nondeterministic",
    )

    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
Determinism is the property of a {FUNCTION.key.get_reference()} or process whereby its
{OUTPUT.key.get_reference()} is fully determined by its {INPUT_DATA.key.get_reference("input")}: given the same
{INPUT_DATA.key.get_reference(phrase="input")}, it always produces the same
{RESULT.key.get_reference(phrase="result")} by following the same
{SEQUENCE.key.get_reference()} of steps, with no {RANDOMNESS.key.get_reference()}, arbitrary choice, or
{VARIATION.key.get_reference()} between {CALL.key.get_reference(phrase="calls")}.

---

The {FUNCTION.key.get_reference(phrase="function")} f(x) = x + 1 has determinism: every {CALL.key.get_reference()}
with the {INPUT_DATA.key.get_reference(phrase="input")} 3 returns 4. A {FUNCTION.key.get_reference(phrase="function")}
g(x) that returns x plus a {RANDOMNESS.key.get_reference(phrase="random")} number lacks
determinism: {CALL.key.get_reference(phrase="calling")} g(3) might return 4 on one {CALL.key.get_reference()} and 7
on the next, because the {OUTPUT.key.get_reference()} depends on more than just the
{INPUT_DATA.key.get_reference(phrase="input")}.

:::question
In this example, why is f deterministic while g is not?
- A) Because f is faster
- B) Because every {CALL.key.get_reference(phrase="call")} of f with the same {INPUT_DATA.key.get_reference(phrase="input")} returns the same {RESULT.key.get_reference(phrase="result")}, while the {OUTPUT.key.get_reference(phrase="output")} of g depends on more than its {INPUT_DATA.key.get_reference(phrase="input")}
- C) Because g has no {INPUT_DATA.key.get_reference(phrase="input")}
- D) Because f uses repetition
Correct: B
:::
"""


DETERMINISM = _Determinism(DefinitionKey(name="determinism", field=FieldName.MATHEMATICS))

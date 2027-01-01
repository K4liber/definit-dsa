from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.term import TERM


class _Fibonacci(Definition):
    plain_mentions = ("refers",)

    def _get_content(self) -> str:
        return f"""
Fibonacci commonly refers to the Fibonacci 
{SEQUENCE.key.get_reference("sequence")} (F0, F1, F2, ...) defined by:

- F0 = 0

- F1 = 1

- Fn = Fn-1 + Fn-2 for n ≥ 2

Each {TERM.key.get_reference(phrase="term")} is an {INTEGER.key.get_reference("integer")}.

---

First few {TERM.key.get_reference(phrase="terms")} of the Fibonacci {SEQUENCE.key.get_reference("sequence")}:

  F0 = 0

  F1 = 1

  F2 = F1 + F0 = 1 + 0 = 1

  F3 = F2 + F1 = 1 + 1 = 2

  F4 = F3 + F2 = 2 + 1 = 3

  F5 = F4 + F3 = 3 + 2 = 5

  F6 = F5 + F4 = 5 + 3 = 8

The {SEQUENCE.key.get_reference()} begins with: 0, 1, 1, 2, 3, 5, 8.

:::question
The Fibonacci {SEQUENCE.key.get_reference(phrase="sequence")} starts F0 = 0, F1 = 1, and each later {TERM.key.get_reference(phrase="term")} is the sum of the two preceding ones. What is F5?
- A) 3
- B) 8
- C) 5
- D) 13
Correct: C
:::
"""


FIBONACCI = _Fibonacci(
    key=DefinitionKey(
        name="fibonacci",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("Fibonacci sequence",),
)

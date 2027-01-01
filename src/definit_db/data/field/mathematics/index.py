from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Index(Definition):
    forms = (
        "indices",
        "indexing",
    )

    plain_mentions = (
        "based",
        "context",
        "reference",
    )

    def _get_content(self) -> str:
        return f"""
An {INTEGER.key.get_reference()} value that identifies the position of an {ITEM.key.get_reference(phrase="element")}
within a {SEQUENCE.key.get_reference()}. Indices are used to access, modify, or reference specific
{ITEM.key.get_reference(phrase="elements")}, and can be zero-based (starting at 0) or one-based (starting at 1)
depending on the context.

---

Given the {SEQUENCE.key.get_reference()} ['a', 'b', 'c', 'd']:

  Zero-based indices: 0 → 'a',  1 → 'b',  2 → 'c',  3 → 'd'

  One-based  indices: 1 → 'a',  2 → 'b',  3 → 'c',  4 → 'd'

Using zero-based indexing, the {ITEM.key.get_reference(phrase="element")} at index 2 is 'c'.

:::question
An {INTEGER.key.get_reference(phrase="integer")} value can identify the position of an {ITEM.key.get_reference(phrase="element")} within a {SEQUENCE.key.get_reference(phrase="sequence")}. Using zero-based indexing (starting at 0) on ['a', 'b', 'c', 'd'], which {ITEM.key.get_reference(phrase="element")} is at position 2?
- A) 'a'
- B) 'b'
- C) 'c'
- D) 'd'
Correct: C
:::
"""


INDEX = _Index(DefinitionKey(name="index", field=FieldName.MATHEMATICS))

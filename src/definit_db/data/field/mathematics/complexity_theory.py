from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.boolean import BOOLEAN
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.hardware import HARDWARE
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.complexity import COMPLEXITY
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.relation import RELATION
from definit_db.data.field.mathematics.resources import RESOURCES
from definit_db.data.field.mathematics.solution import SOLUTION


class _ComplexityTheory(Definition):
    forms = ("complexity classes",)

    plain_mentions = ("branch", "space")

    def _get_content(self) -> str:
        return f"""
The branch of study that analyzes the {RESOURCES.key.get_reference(phrase="resources")} (such as time and space)
required to {SOLUTION.key.get_reference(phrase="solve")}
{PROBLEM.key.get_reference(phrase="problems")} by {COMPLEXITY.key.get_reference(phrase="complexity")} classes. It groups
{PROBLEM.key.get_reference(phrase="problems")} by their intrinsic difficulty and studies
{RELATION.key.get_reference(phrase="relationships")} between those classes, such as which
{PROBLEM.key.get_reference(phrase="problems")} are tractable, which are equivalent in {COMPLEXITY.key.get_reference(phrase="hardness")},
and which are harder than others.

---

Complexity theory classifies {PROBLEM.key.get_reference(phrase="problems")} like "can this
{BOOLEAN.key.get_reference(phrase="Boolean")} formula be satisfied?" according to whether they can be {SOLUTION.key.get_reference(phrase="solved")}
{EFFICIENCY.key.get_reference(phrase="efficiently")}, whether proposed answers can be checked
{EFFICIENCY.key.get_reference(phrase="efficiently")}, and how those classes are connected by
{RELATION.key.get_reference(phrase="relationships")} of difficulty. A central question in the area is whether every
{PROBLEM.key.get_reference(phrase="problem")} whose answer can be checked quickly can also be {SOLUTION.key.get_reference(phrase="solved")} quickly.

:::question
A field groups {PROBLEM.key.get_reference(phrase="problems")} by the {RESOURCES.key.get_reference(phrase="resources")} they require and their intrinsic difficulty. Which option best classifies this field?
- A) The {EFFICIENCY.key.get_reference(phrase="efficiency")} of one fixed {PROBLEM.key.get_reference(phrase="problem")} only
- B) The {RESOURCES.key.get_reference(phrase="resources")} required to {SOLUTION.key.get_reference(phrase="solve")} {PROBLEM.key.get_reference(phrase="problems")}, grouping them by intrinsic difficulty into complexity classes
- C) {COMPUTER.key.get_reference(phrase="Computer")} {HARDWARE.key.get_reference(phrase="hardware")}
- D) {DATA.key.get_reference(phrase="Data")} {STORAGE.key.get_reference(phrase="storage")}
Correct: B
:::
"""


COMPLEXITY_THEORY = _ComplexityTheory(
    key=DefinitionKey(
        name="complexity theory",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("computational complexity theory",),
)

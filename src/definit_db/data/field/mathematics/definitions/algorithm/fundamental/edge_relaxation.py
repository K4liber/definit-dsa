from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.weight import WEIGHT
from definit_db.data.field.mathematics.definitions.graph.edge import EDGE


class _EdgeRelaxation(Definition):
    forms = ("relax", "relaxed", "relaxation", "relaxations", "relaxing")

    def _get_content(self) -> str:
        return f"""
To relax an {EDGE.key.get_reference(phrase="edge")} from u to v, check whether reaching u and then following that
{EDGE.key.get_reference(phrase="edge")} gives a lower cost to reach v from the start. If so, replace the current
estimate for v with the cost to reach u plus the {EDGE.key.get_reference(phrase="edge")}
{WEIGHT.key.get_reference(phrase="weight")}.

---

If the estimate for u is 4 and the {EDGE.key.get_reference(phrase="edge")} has
{WEIGHT.key.get_reference(phrase="weight")} 3, relaxation lowers an estimate of 9 for v to 7. An estimate of 6
stays unchanged.
"""


EDGE_RELAXATION = _EdgeRelaxation(
    key=DefinitionKey(name="edge relaxation", field=FieldName.MATHEMATICS),
)

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.artificial_intelligence.retrieval.chunking import CHUNKING
from definit_db.data.field.computer_science.definitions.data_structure.fundamental.map import MAP
from definit_db.data.field.computer_science.definitions.fundamental.dataset import DATASET
from definit_db.data.field.computer_science.definitions.fundamental.key import KEY
from definit_db.data.field.computer_science.definitions.fundamental.parallelism import PARALLELISM
from definit_db.data.field.computer_science.definitions.fundamental.programming_model import PROGRAMMING_MODEL
from definit_db.data.field.computer_science.definitions.fundamental.worker import WORKER
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.partitioning import PARTITIONING
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT
from definit_db.data.field.mathematics.definitions.fundamental.transformation import TRANSFORMATION


class _MapReduce(Definition):
    plain_mentions = (
        "processing",
        "reduce",
    )

    def _get_content(self) -> str:
        return f"""
A {PROGRAMMING_MODEL.key.get_reference(phrase="programming model")} for processing large 
{DATASET.key.get_reference(phrase="datasets")} by splitting work into two phases:

- {MAP.key.get_reference(phrase="map")}: {TRANSFORMATION.key.get_reference(phrase="transform")} {INPUT_DATA.key.get_reference(phrase="input")} records into
intermediate {KEY.key.get_reference(phrase="key")}/value pairs (conceptually a
{MAP.key.get_reference(phrase="map")}).
- reduce: aggregate the intermediate values for each {KEY.key.get_reference(phrase="key")}.

MapReduce enables {PARALLELISM.key.get_reference()} by {PARTITIONING.key.get_reference(phrase="distributing")} the {MAP.key.get_reference(phrase="map")} and reduce
work across many {WORKER.key.get_reference(phrase="workers")}.

---

To count how often each word appears in a large {DATASET.key.get_reference(phrase="dataset")} of documents, the
{DATASET.key.get_reference(phrase="dataset")} is first split into {CHUNKING.key.get_reference(phrase="chunks")}, and each {CHUNKING.key.get_reference(phrase="chunk")} is assigned to a different
{WORKER.key.get_reference(phrase="worker")}. During the {MAP.key.get_reference(phrase="map")} phase, each
{WORKER.key.get_reference(phrase="worker")} reads the words in its {CHUNKING.key.get_reference(phrase="chunk")} and turns every word into a (word, 1) pair. All
intermediate pairs are then grouped by word, so every pair that shares the same word lands together regardless of which
{WORKER.key.get_reference(phrase="worker")} produced it. During the reduce phase,
{WORKER.key.get_reference(phrase="workers")} are each assigned a group of words; each reduce
{WORKER.key.get_reference(phrase="worker")} adds the counts for its words, producing a single (word, total)
{RESULT.key.get_reference(phrase="result")} per
word. Because the {MAP.key.get_reference(phrase="map")} and reduce work is spread across many
{WORKER.key.get_reference(phrase="workers")} at once, the counting is done in
{PARALLELISM.key.get_reference(phrase="parallel")} and finishes much faster than reading the documents one by one.
"""


MAPREDUCE = _MapReduce(
    key=DefinitionKey(
        name="MapReduce",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["map-reduce"],
)

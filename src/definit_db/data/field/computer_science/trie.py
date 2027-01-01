from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.string import STRING
from definit_db.data.field.computer_science.string_prefix import STRING_PREFIX
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.set import SET
from definit_db.data.field.mathematics.tree import TREE


class _Trie(Definition):
    forms = ("tries",)
    plain_mentions = (
        "branch",
        "means",
        "passes",
        "type",
    )

    def _get_content(self) -> str:
        return f"""
A type of {TREE.key.get_reference(phrase="tree")} {DATA_STRUCTURE.key.get_reference(phrase="data structure")} 
used to {STORAGE.key.get_reference(phrase="store")} a dynamic 
{SET.key.get_reference(phrase="set")} of {STRING.key.get_reference(phrase="strings")}, where each
{NODE.key.get_reference(phrase="node")} represents a single {CHARACTER.key.get_reference(phrase="character")} of a
{STRING.key.get_reference(phrase="string")}. The {PATH.key.get_reference(phrase="path")} from the
{ROOT.key.get_reference(phrase="root")} to a
{NODE.key.get_reference(phrase="node")} represents a {STRING_PREFIX.key.get_reference(phrase="prefix")} shared by
every {STRING.key.get_reference(phrase="string")}
that passes through it. The main advantage of a trie is {EFFICIENCY.key.get_reference(phrase="efficient")}
retrieval of
{STRING.key.get_reference(phrase="strings")} with common {STRING_PREFIX.key.get_reference(phrase="prefixes")}.

---

{STORAGE.key.get_reference(phrase="Storing")} the words `tea`, `ten`, and `in` starts at a {ROOT.key.get_reference(phrase="root node")}. Under the
{ROOT.key.get_reference(phrase="root")}, a {CHILD.key.get_reference(phrase="child")} `t` and a
{CHILD.key.get_reference(phrase="child")} `i` branch off. From `t`, a {CHILD.key.get_reference(phrase="child")} `e` is
added, which then has two {CHILD.key.get_reference(phrase="children")} `a` and `n` to complete `tea` and `ten`.
From `i`, a {CHILD.key.get_reference(phrase="child")} `n` completes `in`. Looking up any word means walking from the
{ROOT.key.get_reference(phrase="root")} along its {CHARACTER.key.get_reference(phrase="characters")} one
{NODE.key.get_reference(phrase="node")} at a time.

:::question
In a trie, what does the {PATH.key.get_reference(phrase="path")} from the {ROOT.key.get_reference(phrase="root")} to a {NODE.key.get_reference(phrase="node")} represent?
- A) A single {CHARACTER.key.get_reference(phrase="character")}
- B) A single {NODE.key.get_reference(phrase="node")}
- C) A {STRING_PREFIX.key.get_reference(phrase="prefix")} shared by every {STRING.key.get_reference(phrase="string")} through that {NODE.key.get_reference(phrase="node")}
- D) An ending
Correct: C
:::
"""


TRIE = _Trie(
    key=DefinitionKey(
        name="trie",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["prefix tree", "digital tree"],
)

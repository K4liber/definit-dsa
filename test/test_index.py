import importlib
import pkgutil
from collections import Counter
from collections import deque

from definit.definition.definition import Definition

import definit_db
from definit_db.data.field import FieldName
from definit_db.data.field.index import get_index

_field_to_number_of_definitions = {
    FieldName.COMPUTER_SCIENCE: 239,
    FieldName.MATHEMATICS: 281,
}


def test_index_loads_and_length() -> None:
    """By loading the index we check that there are no circular imports between definitions."""
    index = get_index()
    assert len(index) == sum(_field_to_number_of_definitions.values())
    assert Counter(definition_key.field for definition_key in index) == _field_to_number_of_definitions


def test_all_definitions_in_index() -> None:
    all_definitions = _get_all_definitions()
    definitions_diff = all_definitions - set(get_index().values())
    assert not definitions_diff, (
        f"The following definitions are missing in the indexes: "
        f"{', '.join(definition.key.name for definition in definitions_diff)}"
    )


def _get_all_definitions() -> set[Definition]:
    """Collect and return Definition subclasses recursively."""
    for _, name, _ in pkgutil.walk_packages(definit_db.__path__, definit_db.__name__ + "."):
        importlib.import_module(name)

    all_definitions: set[Definition] = set()
    q = deque([Definition])

    while q:
        cls = q.popleft()
        for definition_class in cls.__subclasses__():
            # search for all instances of the definition class
            definition_class_module_path = definition_class.__module__
            definition_class_module = __import__(definition_class_module_path, fromlist=[""])
            definitions = {
                definition_class_module.__dict__[name]
                for name in dir(definition_class_module)
                if isinstance(definition_class_module.__dict__[name], Definition)
                and definition_class_module.__dict__[name].__module__ == definition_class_module_path
            }
            assert len(definitions) == 1, (
                f"Expected exactly one instance of {definition_class.__name__}, found {len(definitions)}, "
                f"module: {definition_class_module_path}."
            )
            definition = definitions.pop()

            if definition not in all_definitions:
                all_definitions.add(definition)
                q.append(definition_class)

    return all_definitions

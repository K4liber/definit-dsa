from pathlib import Path

import pytest
from definit.db.md import DatabaseMd
from definit.definition.definition import Definition

from definit_db.data.field import FieldName
from definit_db.serialize import _FIELDS  # type: ignore
from definit_db.serialize import serialize
from definit_db.serialize import verify_definitions_package


def test_generate_and_load() -> None:
    # Given, When
    db_path = serialize()
    db_md = DatabaseMd(data_md_path=db_path, load_cache=True)
    index = db_md.get_index()
    dag = db_md.get_dag(definition_keys=index)
    definition_levels = dag.get_definition_levels()

    level_to_definitions: dict[int, list[Definition]] = {}

    for definition, level in definition_levels:
        level_to_definitions.setdefault(level, []).append(definition)

    level_to_number_of_definitions = {level: len(definitions) for level, definitions in level_to_definitions.items()}
    expected_level_to_number_of_definitions = {
        0: 3,
        1: 8,
        2: 18,
        3: 15,
        4: 19,
        5: 15,
        6: 19,
        7: 21,
        8: 12,
        9: 6,
        10: 5,
        11: 14,
        12: 19,
        13: 29,
        14: 14,
        15: 21,
        16: 29,
        17: 16,
        18: 7,
        19: 18,
        20: 11,
        21: 6,
        22: 4,
        23: 10,
        24: 9,
        25: 11,
        26: 14,
        27: 13,
        28: 14,
        29: 12,
        30: 12,
        31: 9,
        32: 11,
        33: 22,
        34: 10,
        35: 1,
        36: 8,
        37: 2,
        38: 1,
    }
    assert level_to_number_of_definitions == expected_level_to_number_of_definitions


@pytest.mark.parametrize("field", _FIELDS)
def test_verify_definitions_package(repo_root_dir: Path, field: FieldName) -> None:
    # Given
    definitions_path = repo_root_dir / "src" / "definit_db" / "data" / "field" / field / "definitions"
    # When
    verify_definitions_package(definitions_path=definitions_path)
    # Then
    assert True

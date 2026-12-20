from pathlib import Path

import pytest
from definit.db.md import DatabaseMd
from definit.definition.definition import Definition

from definit_db.data.field import FieldName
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
        1: 5,
        2: 13,
        3: 15,
        4: 9,
        5: 15,
        6: 7,
        7: 7,
        8: 16,
        9: 15,
        10: 16,
        11: 13,
        12: 12,
        13: 11,
        14: 6,
        15: 11,
        16: 17,
        17: 15,
        18: 16,
        19: 22,
        20: 23,
        21: 21,
        22: 18,
        23: 19,
        24: 21,
        25: 17,
        26: 19,
        27: 27,
        28: 22,
        29: 25,
        30: 14,
        31: 15,
        32: 7,
        33: 8,
        34: 6,
        35: 5,
    }
    assert level_to_number_of_definitions == expected_level_to_number_of_definitions


@pytest.mark.parametrize("field", list(FieldName))
def test_verify_definitions_package(repo_root_dir: Path, field: FieldName) -> None:
    # Given
    definitions_path = repo_root_dir / "src" / "definit_db" / "data" / "field" / field / "definitions"
    # When
    verify_definitions_package(definitions_path=definitions_path)
    # Then
    assert True

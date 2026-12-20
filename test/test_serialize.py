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
        1: 6,
        2: 13,
        3: 16,
        4: 12,
        5: 17,
        6: 13,
        7: 9,
        8: 16,
        9: 17,
        10: 15,
        11: 14,
        12: 13,
        13: 12,
        14: 5,
        15: 14,
        16: 19,
        17: 25,
        18: 19,
        19: 16,
        20: 21,
        21: 27,
        22: 28,
        23: 24,
        24: 23,
        25: 20,
        26: 18,
        27: 17,
        28: 14,
        29: 17,
        30: 13,
        31: 5,
        32: 4,
        33: 1,
        34: 1,
        35: 4,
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

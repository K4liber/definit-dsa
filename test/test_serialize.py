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
        0: 10,
        1: 10,
        2: 9,
        3: 17,
        4: 12,
        5: 15,
        6: 13,
        7: 9,
        8: 17,
        9: 14,
        10: 19,
        11: 11,
        12: 11,
        13: 9,
        14: 10,
        15: 11,
        16: 18,
        17: 17,
        18: 9,
        19: 7,
        20: 5,
        21: 8,
        22: 22,
        23: 15,
        24: 24,
        25: 23,
        26: 21,
        27: 20,
        28: 18,
        29: 16,
        30: 18,
        31: 20,
        32: 17,
        33: 18,
        34: 18,
        35: 13,
        36: 7,
        37: 9,
        38: 7,
        39: 14,
        40: 5,
        41: 1,
    }
    assert level_to_number_of_definitions == expected_level_to_number_of_definitions


@pytest.mark.parametrize("field", list(FieldName))
def test_verify_definitions_package(repo_root_dir: Path, field: FieldName) -> None:
    # Given
    definitions_path = repo_root_dir / "src" / "definit_db" / "data" / "field" / field
    # When
    verify_definitions_package(definitions_path=definitions_path)
    # Then
    assert True


def test_verify_definitions_package_rejects_subdirectories(tmp_path: Path) -> None:
    (tmp_path / "__init__.py").touch()
    (tmp_path / "nested").mkdir()

    with pytest.raises(ValueError, match="Unexpected subdirectory"):
        verify_definitions_package(definitions_path=tmp_path)

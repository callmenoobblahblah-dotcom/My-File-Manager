
import pytest

from src.file_manager.operations import (
    create_directory,
    create_file,
    rename_item,
    move_item,
    delete_item
)


def test_create_directory(tmp_path):
    new_dir = tmp_path / "new_folder"

    result = create_directory(new_dir)

    assert result == new_dir
    assert new_dir.exists()
    assert new_dir.is_dir()


def test_create_file(tmp_path):
    new_file = tmp_path / "notes.txt"

    result = create_file(new_file, "Hello Python")

    assert result == new_file
    assert new_file.exists()
    assert new_file.is_file()
    assert new_file.read_text() == "Hello Python"


def test_rename_item(tmp_path):
    old_file = tmp_path / "old.txt"
    new_file = tmp_path / "new.txt"

    old_file.write_text("Test content")

    result = rename_item(old_file, new_file)

    assert result == new_file
    assert not old_file.exists()
    assert new_file.exists()
    assert new_file.read_text() == "Test content"


def test_move_item(tmp_path):
    source_dir = tmp_path / "source"
    destination_dir = tmp_path / "destination"

    source_dir.mkdir()
    destination_dir.mkdir()

    file = source_dir / "notes.txt"
    file.write_text("Test content")

    result = move_item(file, destination_dir)

    moved_file = destination_dir / "notes.txt"

    assert result == moved_file
    assert not file.exists()
    assert moved_file.exists()
    assert moved_file.read_text() == "Test content"


def test_delete_file(tmp_path):
    file = tmp_path / "notes.txt"
    file.write_text("Test content")

    delete_item(file)

    assert not file.exists()


def test_delete_empty_directory(tmp_path):
    folder = tmp_path / "empty_folder"
    folder.mkdir()

    delete_item(folder)

    assert not folder.exists()


def test_delete_directory_recursively(tmp_path):
    folder = tmp_path / "folder"
    folder.mkdir()

    file = folder / "notes.txt"
    file.write_text("Test content")

    delete_item(folder, recursive=True)

    assert not folder.exists()


def test_create_file_does_not_overwrite(tmp_path):
    file = tmp_path / "notes.txt"
    file.write_text("Original content")

    with pytest.raises(FileExistsError):
        create_file(file, "New content")

    assert file.read_text() == "Original content"


def test_rename_missing_file(tmp_path):
    source = tmp_path / "missing.txt"
    destination = tmp_path / "new.txt"

    with pytest.raises(FileNotFoundError):
        rename_item(source, destination)


def test_delete_missing_file(tmp_path):
    file = tmp_path / "missing.txt"

    with pytest.raises(FileNotFoundError):
        delete_item(file)


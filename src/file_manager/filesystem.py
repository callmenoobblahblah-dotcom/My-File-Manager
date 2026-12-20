
from pathlib import Path


def list_directory(directory: str | Path) -> list[Path]:
    """Return files and folders inside a directory."""

    directory_path = Path(directory)

    if not directory_path.exists():
        raise FileNotFoundError(f"Directory doesn't exist: {directory_path}")

    if not directory_path.is_dir():
        raise NotADirectoryError(f"Not a directory: {directory_path}")

    return list(directory_path.iterdir())


def separate_contents(
    contents: list[Path]
) -> tuple[list[Path], list[Path]]:
    """Separate directory contents into files and folders."""

    files = []
    folders = []

    for item in contents:
        if item.is_file():
            files.append(item)

        elif item.is_dir():
            folders.append(item)

    return files, folders


def get_file_info(path: str | Path) -> dict:
    """Return information about a file or folder."""

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"Path doesn't exist: {path}")

    if path.is_file():
        item_type = "File"
        extension = path.suffix
        size = path.stat().st_size

    elif path.is_dir():
        item_type = "Folder"
        extension = None
        size = None

    else:
        item_type = "Other"
        extension = None
        size = path.stat().st_size

    return {
        "name": path.name,
        "type": item_type,
        "extension": extension,
        "size": size
    }


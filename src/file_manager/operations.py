
from pathlib import Path
import shutil


def create_directory(
    path: str | Path,
    parents: bool = False,
    exist_ok: bool = False
) -> Path:
    """Create a directory and return its path."""

    path = Path(path)
    path.mkdir(parents=parents, exist_ok=exist_ok)

    return path


def create_file(
    path: str | Path,
    content: str = ""
) -> Path:
    """Create a new file and optionally write content."""

    path = Path(path)

    with path.open("x", encoding="utf-8") as file:
        file.write(content)

    return path


def rename_item(
    source: str | Path,
    destination: str | Path
) -> Path:
    """Rename a file or folder."""

    source = Path(source)
    destination = Path(destination)

    if not source.exists():
        raise FileNotFoundError(f"Source doesn't exist: {source}")

    if destination.exists():
        raise FileExistsError(
            f"Destination already exists: {destination}"
        )

    return source.rename(destination)


def move_item(
    source: str | Path,
    destination: str | Path
) -> Path:
    """Move a file or folder to a destination."""

    source = Path(source)
    destination = Path(destination)

    if not source.exists():
        raise FileNotFoundError(f"Source doesn't exist: {source}")

    # If destination is a directory, move inside it.
    if destination.is_dir():
        destination = destination / source.name

    if destination.exists():
        raise FileExistsError(
            f"Destination already exists: {destination}"
        )

    shutil.move(str(source), str(destination))

    return destination


def delete_item(
    path: str | Path,
    recursive: bool = False
) -> None:
    """Delete a file or folder."""

    path = Path(path)

    if not path.exists() and not path.is_symlink():
        raise FileNotFoundError(f"Path doesn't exist: {path}")

    if path.is_symlink() or path.is_file():
        path.unlink()

    elif path.is_dir():
        if recursive:
            shutil.rmtree(path)
        else:
            path.rmdir()

    else:
        path.unlink()


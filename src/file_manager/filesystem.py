from pathlib import Path
def list_directory(directory: str|Path)-> list[Path]:
	
	"""
		Return files and folders inside a directory
	"""
	directory_path=Path(directory)
	if not directory_path.exists():
		raise FileNotFoundError(f"Directory doesnt exist: {directory_path}")
	if not directory_path.is_dir():
		raise NotADirectoryError(f"Not a directory: {directory_path}")
	return list(directory_path.iterdir())



def separate_contents(
    contents: list[Path]
) -> tuple[list[Path], list[Path]]:

    files = []
    folders = []

    for item in contents:
        if item.is_file():
            files.append(item)

        elif item.is_dir():
            folders.append(item)

    return files, folders

from pathlib import Path
def list_directory(directory: str|Path)-> list[Path]:
	
	"""
		Return files and folders inside a directory
	"""
	directory_path=Path(directory)
	if not directory_path.exists():
		raise FileNotFoundError(f"Directory doesnt exist: {path}")
	if not directory_path.is_dir():
		raise NotADirectoryError(f"Not a directory: {path}")
	return list(directory_path.iterdir())

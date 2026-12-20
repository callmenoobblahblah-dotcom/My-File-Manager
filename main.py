
from pathlib import Path

from src.file_manager.filesystem import (
    list_directory,
    separate_contents,
    get_file_info
)

from src.file_manager.operations import (
    create_directory,
    create_file,
    rename_item,
    move_item,
    delete_item
)


directory = Path.cwd()

contents = list_directory(directory)

files, folders = separate_contents(contents)

print("FOLDERS:")

for folder in folders:
    print(get_file_info(folder))


print("\nFILES:")

for file in files:
    print(get_file_info(file))


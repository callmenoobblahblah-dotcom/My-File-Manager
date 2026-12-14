from pathlib import Path
from src.file_manager.filesystem import list_directory, separate_contents

# Get the home directory
directory = Path.cwd()

# Get all contents
contents = list_directory(directory)

# Separate files and folders
files, folders = separate_contents(contents)

# Display folders
print("FOLDERS:")
for folder in folders:
    print(folder.name)

# Display files
print("\nFILES:")
for file in files:
    print(file.name)

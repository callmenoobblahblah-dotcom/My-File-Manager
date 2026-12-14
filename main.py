from pathlib import Path
from src.file_manager.filesystem import list_directory

# Get the home directory
directory = Path.cwd()

# Call our function
contents = list_directory(directory)

# Display the results
for item in contents:
    print(item.name)

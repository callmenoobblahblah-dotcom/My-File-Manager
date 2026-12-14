PROJECT ROADMAP
=========================================
Phase 1 — Foundation			:
Start here				:
- Set up project structure.		:
- Learn pathlib and os.			:
- Read directory contents.		:
- Display files and folders.		:
Phase 2 — Terminal interface		:
- Learn Textual.			:
- Create a file browser.		:
- Navigate with arrow keys.		:
- Select files and folders.		:
Phase 3 — File operations		:
- Copy and move files.			:
- Rename files.				:
- Delete files with confirmation.	:
- Create folders.			:
Phase 4 — Advanced features		:
- Search files.				:
- File previews.			:
- Multiple panels.			:
- Tabs and sorting.			:
Phase 5 — Professional development	:
- Unit testing with pytest.		:
- Logging and error handling.		:
- Configuration and themes.		:
- Git branches and documentation.	:
Phase 6 — Release			:
- Package the application.		:
- Create an executable.			:
- Write installation instructions.	:
- Publish on GitHub.			:
					:
::::::::::::::::::::::::::::::::::::::::::

FOLDER STRUCTURE
================

my-file-manager/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│   └── file_manager/
│       ├── __init__.py
│       ├── app.py
│       ├── filesystem.py
│       └── operations.py
│
└── tests/
    └── test_filesystem.py

Technology  :	Purpose
==================================================
Python	    : Main programming language
Textual     : Terminal user interface
pathlib	    : Working with files and directories
shutil	    : Copying and moving files
pytest	    : Testing our code
Git	    : Tracking changes
GitHub	    : Hosting our project


      File	     :     What you'll implement
=================================================================
main.py	             : Application entry point
app.py	             : Main Textual application
filesystem.py	     : Reading directories and file information
operations.py	     : Copy, move, rename and delete
test_filesystem.py   : Testing filesystem functionality



STATUS NOW ????????

1.Write a Python function called list_directory()in src/file_manager/filesystem.py


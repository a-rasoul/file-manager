# file manager


File Organizer (Python Automation Tool)

A simple and reliable Python automation script that organizes files in a directory based on their file extensions.



Features

Automatically sorts files by file extension

Creates destination folders dynamically

Handles files without extensions using an "unknown" folder

Prevents overwriting files with the same name

Cross-platform (Windows, macOS, Linux)

Uses only Python standard library modules

How It Works

The script scans a target directory, detects each file’s extension, creates a corresponding folder, and moves the file into that folder.

Example:

Before:

target_folder/

document.pdf

image.jpg

archive.zip

script

After:

target_folder/

pdf/

document.pdf

jpg/

image.jpg

zip/

archive.zip

unknown/

script

Requirements

Python 3.8 or higher

No external dependencies

Usage

Clone the repository or download the script

Run the script from the terminal:

python file_organizer.py

Enter the path of the directory you want to organize when prompted

Notes

Existing folders are not affected

Files with duplicate names are automatically renamed to avoid overwriting

The script processes only files, not subdirectories

License

This project is provided for educational and automation purposes.
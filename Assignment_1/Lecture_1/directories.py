# Import necessary packages
import os


# A function that checks if file is hidden.
# Starts with "." or "_"
def isHidden(file_name: str) -> bool:
    dot = file_name.startswith(".")
    underscore = file_name.startswith("_")
    return dot or underscore


# Prints files and directories inside current directory
def print_files(path: str, indent: int = 0) -> None:

    path_entries = os.scandir(path)

    for entry in path_entries:

        if isHidden(entry.name):
            continue

        if entry.is_dir():
            print(' ' * indent + f'{entry.name}/')
            print_files(entry.path, indent + 4)
        else:
            print(" " * indent + entry.name)


print_files(os.curdir)

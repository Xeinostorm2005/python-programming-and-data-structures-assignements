# Import necessary packages
import os


# A function that checks if file is hidden.
# Starts with "." or "_"
def isHidden(file_name: str) -> bool:
    dot = file_name.startswith(".")
    underscore = file_name.startswith("_")
    return dot or underscore


# Prints files and directories inside current directory
def count_lines(path: str, indent: int = 0) -> tuple[int, int]:

    total_lines = 0
    total_non_empty_lines = 0
    path_entries = os.scandir(path)

    for entry in path_entries:

        if isHidden(entry.name):
            continue

        if entry.name.endswith(".py") and entry.is_file():

            with open(entry.path, 'r', encoding="utf-8") as file:

                for line in file:
                    total_lines += 1

                    if line != "\n":
                        total_non_empty_lines += 1

        if entry.is_dir():
            print(' ' * indent + f'{entry.name}/')
            tuple_with_counts = count_lines(entry.path, indent + 4)
            total_lines += tuple_with_counts[0]
            total_non_empty_lines += tuple_with_counts[1]
        else:
            print(" " * indent + entry.name)

    return total_lines, total_non_empty_lines


with_empty_lines, no_empty_lines = count_lines(os.curdir)
print(f"\nTotal number of {with_empty_lines} lines with empty lines")
print(f"Total number of {no_empty_lines} lines without empty lines")

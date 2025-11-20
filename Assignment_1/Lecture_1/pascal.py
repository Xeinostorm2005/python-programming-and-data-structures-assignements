def pascal_line(n: int) -> None:

    # Creates an empty list and send it with n to the pascal_rec function
    pascal_rec([], n)


def pascal_rec(lst: list, n: int) -> None:
    # Stores temporary data
    length = len(lst)
    new_lst = []

    # Checks if the function should stop
    if n < 0:
        return

    # Checks if the lst is larger than 0
    if length > 0:

        # Creates the new list
        new_lst.append(1)
        for i in range(length - 1):
            new_lst.append(lst[i] + lst[i+1])
        new_lst.append(1)
    else:
        # Add 1 if length is less than 0
        new_lst.append(1)

    # Prints out the new list
    s = " ".join([str(d) for d in new_lst])
    print(f"line {length} -> {s:^20}")

    # Sends it again
    pascal_rec(new_lst, n - 1)


# line 0 -> [1]
# line 1 -> [1, 1]
# line 2 -> [1, 2, 1]
# line 3 -> [1, 3, 3, 1]
# line 4 -> [1, 4, 6, 4, 1]
# line 5 -> [1, 5, 10, 10, 5, 1]
# line 6 -> [1, 6, 15, 20, 15, 6, 1]
pascal_line(6)

# Brute forcing throw a list to find the target sum
def threesum_brute(lst: list, target: int = 0):

    # The length of the list
    n = len(lst)

    # Storing sets of tuples
    triples = set()

    # For every N(i) in the list. (i < j < k)
    for i in range(n):

        # For every N(j) in the list
        for j in range(i + 1, n):

            # For every N(k) in the list
            for k in range(j + 1, n):

                # Checks if n(i) n(i) n(i) equals to the target sum
                if lst[i] + lst[j] + lst[k] == target:

                    # Creates a tuple of 3 numbers, then sorts them.
                    found = tuple(sorted((lst[i], lst[j], lst[k])))

                    # Adds the found tuple of 3 numbers to the triples set
                    triples.add(found)

    # Returns a list with tuples of 3 numbers
    return list(triples)


# d
def threesum_pointers():
    pass

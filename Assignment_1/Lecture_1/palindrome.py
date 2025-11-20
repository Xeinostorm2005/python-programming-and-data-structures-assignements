# ======================= [ I prefer ] =======================
def check_palindrome_in_one_function(text: str) -> bool:
    length = len(text) - 1

    for i in range((length + 1) // 2):

        if text[i] != text[length - i]:
            return False

    return True


# ======================= [ You want ] =======================
def is_palindrome(text: str, first: int, last: int) -> bool:

    if first >= last:
        return True

    if text[first] != text[last]:
        return False

    return is_palindrome(text, first + 1, last - 1)


def check_palindrome(text: str) -> bool:

    length = len(text) - 1
    check = is_palindrome(text, 0, length)

    if not check:
        return False

    return True

def is_palindrome(s: str) -> bool:
    """Return True if s is a palindrome."""
    if s == "".join(reversed(s)):
        return True

    return False

def attempts_until_guess(secret: int, guesses: list[int]) -> int:
    num_guesses = 1
    for guess in guesses:
        if guess != secret:
            num_guesses = num_guesses + 1
        else:
            return num_guesses
    return -1


#  `attempts_until_guess(5, [1, 2, 7, 9])` -> `3`

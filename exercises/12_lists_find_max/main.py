def find_max(nums: list[int]) -> int:
    """Return the maximum value in nums."""
    big_num = float("-inf")

    for num in nums:
        if num > big_num:
            big_num = num
    return big_num

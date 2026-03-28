def sum_list(nums: list[float]) -> float:
    """Return the sum of nums."""

    total = 0

    for num in nums:
        total = num + total
    return total


def average_list(nums: list[float]) -> float:
    """Return the average of nums."""
    return sum(nums) / len(nums)

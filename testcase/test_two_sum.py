import pytest
from two_sum import two_sum


def assert_valid_two_sum(nums, target, result):
    """
    Verify that the returned result is a valid Two Sum answer.

    This helper is useful when multiple correct answers are possible.
    """
    assert result is not None
    assert len(result) == 2

    i, j = result

    assert i != j
    assert 0 <= i < len(nums)
    assert 0 <= j < len(nums)
    assert nums[i] + nums[j] == target


@pytest.mark.parametrize("nums,target,expected", [
    ([2, 7, 11, 15], 9, [0, 1]),
    ([3, 2, 4], 6, [1, 2]),
    ([3, 3], 6, [0, 1]),
    ([-1, -2, -3, -4, -5], -8, [2, 4]),
    ([0, 4, 3, 0], 0, [0, 3]),
    ([1000000000, -1000000000, 5], 0, [0, 1]),
])
def test_two_sum_fixed_answer(nums, target, expected):
    result = two_sum(nums, target)
    assert sorted(result) == sorted(expected)


@pytest.mark.parametrize("nums,target", [
    ([1, 2, 3, 4], 5),
])
def test_two_sum_multiple_valid_answers(nums, target):
    result = two_sum(nums, target)
    assert_valid_two_sum(nums, target, result)


@pytest.mark.parametrize("nums,target", [
    ([1, 2, 3], 7),
])
def test_two_sum_no_solution(nums, target):
    result = two_sum(nums, target)
    assert result is None

from dataclasses import dataclass


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        num_dict: dict[int, int] = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_dict:
                return [num_dict[complement], i]
            num_dict[num] = i
        raise ValueError("No valid pair found")


@dataclass(frozen=True)
class TwoSumTestCase:
    nums: list[int]
    target: int
    expected: list[int]


def run_print_tests() -> None:
    test_cases: list[TwoSumTestCase] = [
        TwoSumTestCase(nums=[2, 7, 11, 15], target=9, expected=[0, 1]),
        TwoSumTestCase(nums=[3, 2, 4], target=6, expected=[1, 2]),
        TwoSumTestCase(nums=[3, 3], target=6, expected=[0, 1]),
    ]

    solver = Solution()
    for index, case in enumerate(test_cases, start=1):
        nums = case.nums
        target = case.target
        expected = case.expected

        print(f"Test {index}: nums={nums}, target={target}, expected={expected}")
        try:
            result = solver.twoSum(nums, target)
            is_pass = sorted(result) == sorted(expected)
            status = "PASS" if is_pass else "FAIL"
            print(f"  result={result} -> {status}")
        except Exception as exc:  # noqa: BLE001
            print(f"  error={exc!r}")


if __name__ == "__main__":
    run_print_tests()

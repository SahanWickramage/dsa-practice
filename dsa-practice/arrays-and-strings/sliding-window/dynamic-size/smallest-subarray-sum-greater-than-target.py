from typing import List

def find_smallest_subarray_sum(nums: List[int], target: int) -> int:
    left = 0
    window_sum = 0
    min_length = float('inf')

    for right in range(len(nums)):
        window_sum += nums[right]

        while window_sum >= target:
            current_length = right - left + 1
            min_length = min(min_length, current_length)
            window_sum -= nums[left]
            left += 1

    return min_length

def main():
    nums = [2, 3, 1, 2, 4, 3]
    target = 7
    print(find_smallest_subarray_sum(nums, target))

if __name__ == '__main__':
    main()
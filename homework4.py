def rearrange_by_frequency(nums: list[int]) -> list[int]:
      frequency = {}

      for num in nums:
        frequency[num] = frequency.get(num, 0) + 1

      result = sorted(nums, key=lambda x: (frequency[x] * -1, x))

      return result


print(rearrange_by_frequency([4, 5, 6, 5, 4, 3, 4]))
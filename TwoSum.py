testList1 = [2, 7, 11, 15]
testTarget1 = 9

testList2 = [3, 2, 4]
testTarget2 = 6

testList3 = [3,3]
testTarget3 = 6


# # My original solution
# class Solution:
#     def twoSum(self, nums: list[int], target: int) -> list[int]:
#         seen = {}  # Stores previously seen numbers as {index: number}
#         x = 0
#         while x < len(nums):  # Loop through each number in nums
#             remainder = target - nums[x]  # Calculate the number needed to reach the target
#             for index in seen:
#                 if seen[index] == remainder:  # Check if a previous value matches the remainder
#                     return [x, index]
#             # If no match was found, store the current index and number
#             seen[x] = nums[x]
#             x += 1

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen= {}
        for index, number in enumerate(nums):
            remainder = target - number
            if remainder in seen:
                return [seen[remainder],index]
            seen[number] = index


solution = Solution()

print(solution.twoSum(testList1, testTarget1))

print(solution.twoSum(testList2, testTarget2))

print(solution.twoSum(testList3, testTarget3))
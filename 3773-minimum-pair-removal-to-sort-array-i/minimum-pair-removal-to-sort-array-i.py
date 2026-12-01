class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        arr = nums[:]
        count = 0

        while True:
            # Check if array is sorted
            sorted_array = True

            for i in range(len(arr) - 1):
                if arr[i] > arr[i + 1]:
                    sorted_array = False
                    break

            if sorted_array:
                break

            # Find adjacent pair with minimum sum
            min_sum = arr[0] + arr[1]
            index = 0

            for i in range(len(arr) - 1):
                current_sum = arr[i] + arr[i + 1]

                if current_sum < min_sum:
                    min_sum = current_sum
                    index = i

            # Merge the pair
            arr[index] = min_sum
            arr.pop(index + 1)

            count += 1

        return count
        
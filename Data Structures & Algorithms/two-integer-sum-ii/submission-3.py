class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #eduardo
        # nums must add to target, cannot be equal
        # make a hashmap of all sums via two pointer
        # make current number be idx 1, and check all other number
        # sum is key, nums are idx
        i = 0
        j = len(numbers)-1
        while i < j:
            num_sum = numbers[i] + numbers[j]

            if num_sum == target:
                return[i+1, j+1]
            elif num_sum < target: #sum is too small move up
                i +=1
            else: #sum is too large move down
                j -= 1

            


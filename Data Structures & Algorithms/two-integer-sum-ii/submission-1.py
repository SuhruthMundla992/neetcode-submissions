class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        pointer1 = 0
        pointer2 = len(numbers) - 1
        output_list = []
        for i in range(len(numbers)):
            if numbers[pointer1] + numbers[pointer2] == target:
                output_list.append(pointer1+1)
                output_list.append(pointer2+1)
                break
            elif numbers[pointer1] + numbers[pointer2] > target:
                pointer2 = pointer2 - 1
            else:
                pointer1 = pointer1 + 1
        return output_list











        
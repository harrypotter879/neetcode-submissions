class Solution:
    def productExceptSelf(self,nums: List[int]) -> List[int]:
        prefix = []
        postfix = []
        mul = 1

        for i in nums:
            mul *= i
            prefix.append(mul)

        mul = 1
        for i in reversed(nums):
            mul *= i
            postfix.append(mul)

        postfix.reverse()
        prefix.insert(0, 1)
        postfix.append(1)

        output = []

        for i in range(len(nums)):
            output.append(prefix[i] * postfix[i + 1])

        return output

        